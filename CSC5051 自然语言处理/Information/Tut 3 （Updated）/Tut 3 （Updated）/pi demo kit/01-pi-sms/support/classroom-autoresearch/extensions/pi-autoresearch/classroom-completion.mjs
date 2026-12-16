// Deterministic stopping policy for the interactive SMS classroom project.
export function completionFor(measurements, candidate, status, limit = 7) {
  const keys = ['analyzer', 'ngram_max', 'C', 'class_weight', 'max_features'];
  const current = [...measurements].reverse().find(row => row.exit_code === 0 && row.result && keys.every(k => row.result.candidate?.[k] === candidate[k]))?.result ?? null;
  const targetMet = !!current && current.false_positives < 2 && current.false_negatives <= 30 && current.train_seconds <= 10;
  if ((status === 'keep' && targetMet) || measurements.length >= limit) {
    return {reason:targetMet ? 'target_achieved' : 'evaluation_limit', targetMet, current, evaluations:measurements.length};
  }
  return null;
}
