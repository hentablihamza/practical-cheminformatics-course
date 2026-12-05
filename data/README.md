# Datasets

The datasets in this folder are small and public, and they are committed so the notebooks can run offline.
Each file keeps the identifiers of its source.

## `esol_delaney.csv`: aqueous solubility (1,128 compounds)

Used in notebook 01, as the warm-up dataset for pandas.

- `compound_id`: source compound name
- `smiles`: structure
- `logS`: measured aqueous solubility, log10(mol/L)

**Source:** the DeepChem / MoleculeNet distribution of the Delaney ESOL set
(https://raw.githubusercontent.com/deepchem/deepchem/master/datasets/delaney-processed.csv),
re-used here via the author's [qsar-split-bench](https://github.com/hentablihamza/qsar-split-bench) repository.

**Cite:** Delaney, J. S. ESOL: Estimating Aqueous Solubility Directly from Molecular Structure.
*J. Chem. Inf. Comput. Sci.* **2004**, *44*, 1000–1005. https://doi.org/10.1021/ci034243x

## `egfr_chembl37_ic50.csv`: EGFR inhibitors (6,871 compounds)

Used in notebooks 02–12, where it is the running example. One row per compound.

- `compound_id`: ChEMBL molecule ID
- `smiles`: curated structure
- `p_activity`: aggregated pIC50 (−log10 of IC50 in mol/L; 6 = 1 µM, 9 = 1 nM)
- `active`: 1 if pIC50 ≥ 7, else 0

**Source:** ChEMBL release 37 (target CHEMBL203, human EGFR, binding IC50), curated with the author's
[chembl-easy](https://github.com/hentablihamza/chembl-easy) pipeline (target resolution, unit
harmonization, mutant/flagged-assay removal, confidence ≥ 9, replicate aggregation).

## `chembl_cache/`: offline cache for notebook 08

A small snapshot of a live ChEMBL REST API query (human acetylcholinesterase, CHEMBL220, binding
IC50, 1,000 records), so notebook 08 runs without internet. Notebook 08 queries the live API first
and only falls back to these files when the API is unreachable. Refresh with
`python scripts/refresh_chembl_cache.py`.

- `target_search_acetylcholinesterase.csv`: target search results
- `activities_CHEMBL220_IC50.csv`: raw activity records
- `metadata.json`: ChEMBL release, query, and retrieval date

## Citing ChEMBL

ChEMBL data come from EMBL-EBI and are distributed under CC BY-SA 3.0. The ChEMBL-derived files above
keep their ChEMBL IDs. If you use them, please cite:

> Zdrazil, B. *et al.* The ChEMBL Database in 2023: a drug discovery platform spanning multiple
> bioactivity data types and time periods. *Nucleic Acids Res.* **2024**, *52*, D1180–D1192.
> https://doi.org/10.1093/nar/gkad1004
