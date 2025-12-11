use pyo3::prelude::*;
use levenshtein::levenshtein;

#[pyfunction]
fn search(targets: Vec<String>, query: String, top_n: usize) -> Vec<(String, usize)> {
    let mut scored_results: Vec<(String, usize)> = targets
        .iter()
        .map(|target| {
            let score = levenshtein(target, &query);
            (target.clone(), score)
        })
        .collect();

    scored_results.sort_by(|a, b| a.1.cmp(&b.1));
    scored_results.into_iter().take(top_n).collect()
}

#[pymodule]
fn fuzzy_fast(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(search, m)?)?;
    Ok(())
}