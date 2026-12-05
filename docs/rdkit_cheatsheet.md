# RDKit cheat sheet

One page, covering what the Practical Cheminformatics Course actually uses.
Rendered to `rdkit_cheatsheet.pdf` by `scripts/build_cheatsheet.py`.
Imports assumed: `from rdkit import Chem, DataStructs` and `from rdkit.Chem import AllChem, Draw`.

## Read and write
- `Chem.MolFromSmiles(s)` | SMILES to Mol, None if it fails
- `Chem.MolFromSmarts(q)` | query pattern, not a molecule
- `Chem.MolToSmiles(m)` | canonical SMILES
- `Chem.MolToInchiKey(m)` | 27-char hash, good for dedup
- `Chem.SDMolSupplier("f.sdf")` | iterate an SD file
- `Chem.SDWriter("out.sdf")` | write Mols, properties included
- `PandasTools.LoadSDF(path)` | SDF to DataFrame (rdkit.Chem.PandasTools)
- `m.SetProp("name", "val")` | attach data to a Mol
- `Chem.AddHs(m)` / `Chem.RemoveHs(m)` | explicit hydrogens

## Atoms, bonds, rings
- `m.GetNumAtoms()` | heavy atoms by default
- `m.GetAtoms()` / `m.GetBonds()` | iterate
- `a.GetSymbol()`, `a.GetIsAromatic()` | per-atom properties
- `a.GetTotalNumHs()`, `a.GetDegree()` | hydrogen and neighbour counts
- `m.GetRingInfo().AtomRings()` | ring membership
- `rdMolDescriptors.CalcMolFormula(m)` | molecular formula

## Descriptors
- `Descriptors.MolWt(m)` | molecular weight
- `Crippen.MolLogP(m)` | calculated logP
- `rdMolDescriptors.CalcTPSA(m)` | polar surface area
- `Lipinski.NumHDonors(m)` / `NumHAcceptors(m)` | H-bond counts
- `Lipinski.NumRotatableBonds(m)` | flexibility
- `rdMolDescriptors.CalcFractionCSP3(m)` | Fsp3
- `QED.qed(m)` | drug-likeness, 0 to 1
- `Descriptors.CalcMolDescriptors(m)` | all ~200 as a dict

## Fingerprints and similarity
- `gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)` | ECFP4-like
- `gen.GetFingerprint(m)` | bit vector
- `gen.GetFingerprintAsNumPy(m)` | numpy row for sklearn
- `MACCSkeys.GenMACCSKeys(m)` | 166 structural keys
- `rdFingerprintGenerator.GetRDKitFPGenerator()` | path-based fingerprint
- `DataStructs.TanimotoSimilarity(a, b)` | one pair
- `DataStructs.BulkTanimotoSimilarity(a, lst)` | one against many
- `DataStructs.DiceSimilarity(a, b)` | Dice coefficient

## Substructure and SMARTS
- `m.HasSubstructMatch(q)` | does it contain the pattern
- `m.GetSubstructMatches(q)` | every match, as atom indices
- `[F,Cl,Br,I]` | any halogen
- `[CX3](=O)[OX2H1]` | carboxylic acid
- `[NX3;H2][#6]` | primary amine
- `[$(a),$(A)]` | recursive SMARTS, OR of patterns
- `FilterCatalogParams.FilterCatalogs.PAINS` | PAINS alerts catalog
- `AllChem.ReplaceSubstructs(m, q, r)` | edit a structure

## Standardize and curate
- `rdMolStandardize.Cleanup(m)` | sanitize and normalize
- `rdMolStandardize.LargestFragmentChooser()` | strip counter-ions
- `rdMolStandardize.Uncharger()` | neutralize where possible
- `rdMolStandardize.TautomerEnumerator()` | canonical tautomer
- `9 - np.log10(ic50_nM)` | IC50 in nM to pIC50

## Scaffolds and clustering
- `MurckoScaffold.GetScaffoldForMol(m)` | Bemis-Murcko scaffold
- `MurckoScaffold.MakeScaffoldGeneric(s)` | generic framework
- `Butina.ClusterData(d, n, cutoff, isDistData=True)` | Taylor-Butina clusters
- `rdMolDescriptors.GetUSRScore(a, b)` | ultrafast shape recognition

## Conformers and 3D
- `p = AllChem.ETKDGv3(); p.randomSeed = 0xf00d` | reproducible embedding
- `AllChem.EmbedMultipleConfs(mh, numConfs=50, params=p)` | add hydrogens first
- `p.pruneRmsThresh = 0.5` | drop near-duplicate conformers
- `AllChem.MMFFOptimizeMoleculeConfs(mh)` | (converged, energy) per conformer
- `rdMolAlign.GetBestRMS(prb, ref)` | symmetry-aware RMSD
- `rdMolAlign.GetO3A(prb, ref, pp, rp).Align()` | align two different molecules
- `rdShapeHelpers.ShapeTanimotoDist(a, b)` | shape distance, 1 - similarity
- `Descriptors3D.NPR1(m)` / `NPR2(m)` | rod / disc / sphere ratios

## Draw
- `Draw.MolToImage(m, size=(300, 250))` | single molecule
- `Draw.MolsToGridImage(mols, molsPerRow=4)` | grid, `legends=` for captions
- `highlightAtoms=` / `highlightAtomLists=` | highlight a match
- `useSVG=False, returnPNG=True` | PNG bytes you can write to a file
- `Draw.DrawMorganBits([(m, bit, info)])` | what a fingerprint bit means
- `IPythonConsole.ipython_useSVG = True` | sharper inline drawings

## Habits worth keeping
- Always check `MolFromSmiles` for None before using the result.
- Standardize before you deduplicate: salts, charges and tautomers hide duplicates.
- A Tanimoto threshold means nothing without the fingerprint that produced it.
- Split on scaffolds or clusters before you believe a model score.
- `RDLogger.DisableLog("rdApp.*")` quiets parser warnings; turn it back on when debugging.
