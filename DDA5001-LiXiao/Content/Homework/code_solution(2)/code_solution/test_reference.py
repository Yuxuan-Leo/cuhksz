"""Independent mathematical and protocol checks; no MNIST download required."""
import unittest
import numpy as np
import torch
import torch.nn.functional as F
import p1
import p2
import p3

class RidgeTests(unittest.TestCase):
    def test_known_polynomial(self):
        x=np.linspace(-1,1,25); y=.3+x+2*x*x
        self.assertLess(np.max(np.abs(p1.design(x)@p1.ridge(x,y,0)-y)),1e-10)

    def test_ridge_normal_equations(self):
        x=np.linspace(-1,1,10); y=x*x+.1*np.cos(x); lam=.1
        X=p1.design(x); w=p1.ridge(x,y,lam)
        self.assertLess(np.linalg.norm(X.T@(X@w-y)/len(y)+lam*w),1e-10)

    def test_cv_folds_and_selection(self):
        x=np.linspace(-1,1,10); y=x*x
        lam,errors,folds=p1.cross_validate(x,y)
        self.assertEqual(sorted(np.concatenate(folds).tolist()),list(range(10)))
        self.assertTrue(all(len(f)==2 for f in folds))
        self.assertEqual(lam,p1.LAMBDAS[np.argmin(errors.mean(axis=1))])

class PCATests(unittest.TestCase):
    def test_centering_and_spectral_error(self):
        rng=np.random.default_rng(7);X=rng.normal(size=(20,12))+3
        mu,U,s=p2.pca(X)
        self.assertTrue(np.allclose((X-mu).mean(axis=1),0))
        errors=[]
        for k in [2,5,12]:
            rec=p2.reconstruct(X,mu,U,k)
            errors.append(np.mean((X-rec)**2))
            self.assertAlmostEqual(errors[-1],np.sum(s[k:]**2)/X.size,places=12)
        self.assertTrue(errors[0]>=errors[1]>=errors[2])
        self.assertLess(errors[-1],1e-20)

class NeuralTests(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1);torch.manual_seed(666)

    def test_shapes_and_counts(self):
        for width,nonlinear,expected in [(0,False,7850),(64,False,50890),(16,True,12730),(64,True,50890),(256,True,203530)]:
            model=p3.build_model(width,nonlinear)
            self.assertEqual(tuple(model(torch.randn(7,784)).shape),(7,10))
            self.assertEqual(p3.parameter_count(model),expected)

    def test_affine_collapse(self):
        model=p3.build_model(64,False).double();X=torch.randn(9,784,dtype=torch.float64)
        W,b=p3.collapse_affine(model)
        self.assertLess((model(X)-F.linear(X,W,b)).abs().max().item(),1e-12)

    def test_relu_is_not_affine(self):
        model=p3.build_model(64,True).double();X=torch.randn(9,784,dtype=torch.float64)
        deviation=model(X)+model(-X)-2*model(torch.zeros_like(X))
        self.assertGreater(deviation.abs().max().item(),1e-3)

    def test_cross_entropy_logits(self):
        logits=torch.tensor([[1.,2.,-1.],[.4,-.8,1.2]],dtype=torch.float64)
        labels=torch.tensor([1,2])
        explicit=(torch.logsumexp(logits,dim=1)-logits[torch.arange(2),labels]).mean()
        self.assertAlmostEqual(F.cross_entropy(logits,labels).item(),explicit.item(),places=14)

    def test_paired_initialization(self):
        torch.manual_seed(666);a=p3.build_model(64,False)
        torch.manual_seed(666);b=p3.build_model(64,True)
        for pa,pb in zip(a.parameters(),b.parameters()):self.assertTrue(torch.equal(pa,pb))

    def test_training_updates_and_eval_does_not(self):
        model=p3.build_model(16,True);X=torch.randn(12,784);y=torch.arange(12)%10
        optimizer=torch.optim.SGD(model.parameters(),lr=.05)
        before=[p.detach().clone() for p in model.parameters()]
        initial=F.cross_entropy(model(X),y).item()
        for _ in range(15):
            optimizer.zero_grad();loss=F.cross_entropy(model(X),y);loss.backward();optimizer.step()
        self.assertLess(F.cross_entropy(model(X),y).item(),initial)
        self.assertTrue(all(not torch.equal(a,b) for a,b in zip(before,model.parameters())))
        saved=[p.detach().clone() for p in model.parameters()]
        p3.evaluate(model,X,y)
        self.assertTrue(all(torch.equal(a,b) for a,b in zip(saved,model.parameters())))

    def test_data_splits(self):
        tr=np.repeat(np.arange(10),1000);te=np.repeat(np.arange(10),250)
        splits=p3.make_splits(tr,te)
        self.assertEqual([len(splits[k]) for k in ['train','validation','test']],[6000,2000,2000])
        self.assertEqual(len(set(splits['train'])&set(splits['validation'])),0)
        for k,y,n in [('train',tr,600),('validation',tr,200),('test',te,200)]:
            self.assertTrue(np.array_equal(np.bincount(y[splits[k]]),np.full(10,n)))

if __name__=='__main__': unittest.main(verbosity=2)
