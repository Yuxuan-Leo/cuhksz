# DDA5001 HW3: complete instructor reference (2026 Fall)

This folder contains complete solutions and reference results. It is **not** a student release or a TODO scaffold. Student-facing function omissions will be decided later.

## Editable homework documents

The parent folder contains two independent complete documents: `DDA5001_HW3_Slu.tex` includes all questions and answers directly, and `DDA5001_HW3.tex` includes only the questions. Both use the original `macro.tex` notation definitions; neither imports the other document or separate answer source files. Edit the solution document directly as before. `make_solution_tables.py` optionally exports fresh numerical snippets into `results/p3/latex_export/` for manual copying; it does not overwrite either homework document.

## Run

Use Python 3.12 and an isolated environment:

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest -v test_reference
.venv/bin/python run_all.py
```

Run commands from this folder. On Windows use the environment's `Scripts/python` executable. Individual problems can be run as `python p1.py`, `python p2.py`, and `python p3.py`. MNIST is downloaded automatically on the first P3 run and cached; it is not bundled with this reference folder. To place that cache elsewhere, run `python run_all.py --mnist-root /your/data/cache`.

## What is fixed

- **P1:** The original 10 training and 10 test pairs are preserved as CSVs. They were converted from the legacy course `training_data.mat` and `test_data.mat`, which are also retained. No new synthetic observations replace them. Five validation folds use `default_rng(666)` and the fixed index order reported in `results/p1/summary.json`. All 9 coefficients, including the intercept, are penalized. The objective is **mean** squared error plus `lambda * ||theta||^2`; this normalization differs from the old sum-of-squares question. All reported errors are MSE, not residual norms.
- **P2:** All 400 original ORL faces are kept at 112 x 92 resolution and scaled by 1/255. Their ordering is subject 1 to 40, image 1 to 10. Center by the mean face, compute a thin SVD, and add the mean face back for reconstruction. Display indices `[0,10,20,30,40]`; the two ranks are 20 and 100. Metric computation uses unclipped reconstructions; clipping is for display only. Eigenface signs have no effect on reconstructions.
- **P3:** Flatten MNIST to 784 features and divide by 255, without augmentation or additional normalization. Use a single fixed class-balanced split: 6000 training, 2000 validation, and 2000 official-test examples. `make_splits` fixes data seed 666 and saves exact indices. Train A, B and all three C widths with seeds 666, 667, 668. CPU, one thread, float32, SGD with learning rate 0.1, momentum 0.9, no weight decay, minibatch size 128 and 30 epochs. Reset the initialization seed for each model; B64/C64 start with identical weights. Each model and seed uses the same minibatch permutations, produced by an independent generator seeded with `seed+1000`.
- B's effective matrix is `W2 @ W1` and its effective intercept is `W2 @ b1 + b2`. The width is 64, so there is no rank bottleneck relative to the 10-class linear model. Equal function classes **do not imply equal optimization trajectories**.
- Model outputs are logits. `CrossEntropyLoss` includes log-softmax; do not softmax its inputs first.
- Epoch 0 is only an initial diagnostic. Choose the lowest-validation-CE checkpoint among epochs 1 to 30, breaking exact ties by the earliest epoch. Select architecture/width by mean selected validation CE over three seeds. **No test metric is computed until all candidates and their validation selection are frozen.** Final test metrics for all five predeclared candidates are reported for comparison only; they do not feed back into selection.
- Small numeric differences across operating systems, libraries and accelerators remain possible. Use the reference CPU setup for the closest reproduction. No particular model ranking, overfitting curve, AI mistake, or chat-turn count is required for full credit.

## Outputs

The shared input datasets are in `../data/`, outside the instructor code folder. Keep that sibling directory when copying this project. `data/p3/mnist_split_indices.npz` is a small input-index file, not a code scaffold.

`results/p1/`: fold-wise validation MSE, two plots, coefficients and final errors.

`results/p2/`: 16 eigenfaces, a 5-by-3 reconstruction comparison, MSE and independent spectral-error checks.

`results/p3/`: per-epoch CSVs (including epoch 0), validation-selected and last-epoch checkpoints, per-run/aggregate metrics, plots, split indices, a pre-test selection record, and a manifest. Standard deviations are sample SDs across the three training seeds, not confidence intervals. The split is fixed, so this is initialization/optimization variability, not uncertainty across newly sampled datasets.

`tests` verify ridge equations, exact polynomial recovery, PCA centering and the discarded-singular-value error formula, parameter counts, affine collapse, ReLU non-affinity, logits/CE consistency, paired initialization, actual weight updates, evaluation immutability and split independence.

## Sources and scope

- P1 data and ORL images: existing DDA5001/MDS5210 teaching materials. ORL/AT&T faces background: https://cam-orl.co.uk/facedatabase.html . Retain the dataset's original rights and attribution.
- MNIST loader: https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.MNIST.html
- PyTorch model building: https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html
- Cross-entropy/logits: https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html
- Reproducibility: https://docs.pytorch.org/docs/stable/notes/randomness.html

The teacher's solution gives a grading rubric for AI collaboration, not a fabricated student conversation. Actual student interactions must be their own.
