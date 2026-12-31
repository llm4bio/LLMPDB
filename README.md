# LLMPDB

[中文版](README.zh-CN.md) · [Evidence for each case](analysis/cases-EN.md) · [Download the transparent overview](LLMPDB-80-EN.png)

**Building Molecular Structures Beyond AlphaFold 3’s Input Limits with Large Language Models**

[Read the bilingual article and explore all 80 cases](https://llm4bio.github.io/blog/llm-build-molecule-structures/) · [Case index](analysis/cases.csv) · [Coordinates](Relaxed) · [Rotations](https://github.com/llm4bio/LLMPDB/releases/tag/v1.0)

What is missing when a drug has an experimental structure for just one of its domains? LLMPDB documents the choices involved in building a particular molecular species. The collection spans 12 modality groups. Its primary entries comprise 49 computational models, 16 mixed or simplified models and 15 experimental references. Some cases include several states, a component reference or parts of a larger assembly.

<p>
  <a href="Relaxed/02_Semaglutide"><img src="Relaxed/02_Semaglutide/media/02_Semaglutide_7KI0.png" width="31%" alt="Semaglutide with a reconstructed lipid arm and GLP-1R"></a>
  <a href="Relaxed/03_T-DM1"><img src="Relaxed/03_T-DM1/media/03_T-DM1.png" width="31%" alt="T-DM1 with four modeled payloads and HER2"></a>
  <a href="Relaxed/19_Inclisiran"><img src="Relaxed/19_Inclisiran/media/19_Inclisiran.png" width="31%" alt="Inclisiran duplex with triantennary GalNAc"></a>
</p>

## Start with a question

- [Semaglutide](Relaxed/02_Semaglutide) uses chain X to mark the reconstructed fatty acid arm at Lys26. The pose is one of many possible arrangements.
- [T-DM1](Relaxed/03_T-DM1) illustrates four selected lysine sites. The product's average drug load of 3.5 leaves the co-occurrence of those sites undetermined. [T-DXd](Relaxed/04_T-DXd) uses eight cysteine attachments.
- [Blinatumomab](Relaxed/30_Blinatumomab) and [dulaglutide](Relaxed/13_Dulaglutide) illustrate how a chosen linker pose affects domain orientation. [Ex3](Relaxed/48_Ex3) supplies six experimental complexes for measurement.
- [Inclisiran](Relaxed/19_Inclisiran) includes a duplex and a separate receptor pose aligned through one sugar branch.
- [AAV2](Relaxed/42_AAV2), the [ciliary doublet](Relaxed/47_Microtubule) and [lanreotide](Relaxed/71_Lanreotide) provide full mmCIFs and PDB partitions in a common frame. Use the full structures for measurements spanning multiple parts. Decompress the two large doublet files with gzip.

The [80 case notes](analysis/cases-EN.md) identify the constraint in each example. [AlphaFold Server](https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/alphafold-server-your-gateway-to-alphafold-3/) accepts 5,000 tokens per job. The archived AAV2 shell alone has 31,140 resolved residues. Semaglutide poses a chemical constraint because Aib is absent from the [Server modification list](https://github.com/google-deepmind/alphafold/blob/c77e5d2a8961d1a353632c462914ff0a32a950f6/server/README.md). [Local AF3](https://github.com/google-deepmind/alphafold3/blob/b29605a1e58b4134fd1cbe410b7bc3746c69cf8a/docs/input.md#user-provided-ccd) accepts custom components, and its [capacity depends on hardware](https://github.com/google-deepmind/alphafold3/blob/82deea9e84e04eec0f48c82ea18a9e02ccac29db/docs/performance.md). These examples assess input requirements and missing evidence. We did not benchmark prediction accuracy.

The [AlphaFold 3 input specification](https://github.com/google-deepmind/alphafold3/blob/b29605a1e58b4134fd1cbe410b7bc3746c69cf8a/docs/input.md#bonds) explains support for custom ligands and bonded atom pairs. This collection examines explicit constraints, sample composition and structural coverage. Comparative prediction accuracy remains untested.

## Files and evidence

Each numbered folder has a case.json record for sources, scope and processing. The [English case index](analysis/cases.csv) summarizes those choices. The [catalogue](Relaxed/catalog.csv), [file-level checks](Relaxed/checks.csv) and [gap list](Relaxed/gaps.csv) carry additional details in Chinese. The 143 PDB files and 35 mmCIF files include computational derivatives and experimental references. Consult the original deposition and [linked literature](analysis/literature.csv) for source attribution. A paper may document a component template only. The [bibliography](analysis/references.bib) includes methods papers.

A language model helped organize evidence, write assembly scripts and investigate geometry flags. Template coordinates, sequence mapping, explicit graph edits and restrained refinement supplied the coordinates. The release includes the resulting files and scripts for the analyses below. Reproducing the original model construction requires additional working inputs.

## Reproduce the analyses

From the repository root, use Python with Gemmi, NumPy, SciPy and OpenMM installed.

~~~sh
python3 analysis/links.py
python3 analysis/ex3.py
python3 analysis/audit.py
~~~

The [connection table](analysis/links.csv) records 24 selected pairs from nine cases. Seven bonds join distinct polymer chains, including H2B–ubiquitin, branched ubiquitin, SpyTag–SpyCatcher and the CaSR–etelcalcetide disulfides. These cannot currently be required through bondedAtomPairs when both partners are specified as polymers. Fourteen attachments use a ligand endpoint. Three disulfides are internal to a single linaclotide component. The counts refer to selected examples and distances in the released files.

The [Ex3 table](analysis/ex3.csv) compares the centroids of 508 shared sEGFR and 168 shared CD3 Cα sites in six deposited structures. LH minus HL is +14.96 Å for closed, +13.15 Å for middle and +8.50 Å for open. The metric describes antigen geometry. Cell membrane spacing and biological activity require separate measurements.

The audit writes [per-file counts](analysis/audit.json) and [scope and flags](analysis/audit_issues.json). The [paired table](analysis/paired_audit.csv) and [initial counts](analysis/baseline.json) document screening before repair. The initial screen found 2,469 threshold violations and 374 review flags. Both counts reached zero under the checks used during repair. There are still 384 recorded protein coordinate gaps. The screen covers standard residue bond lengths, selected stereocenters, explicit connectivity, unusually short contacts and obvious overcoordination within individual files. Further validation would be required for all-atom clashes, unusual chemistry, contacts across partitions, conformational populations and agreement with experimental density.

## Images and rotations

The 146 views cover every PDB plus three complete assemblies. Each media directory contains 2160 × 2700 transparent PNGs. Match the filename stem to the MP4 and GIF in the release. [Media checksums](analysis/media.csv) include file sizes, dimensions, duration and frame counts. Each MP4 is an eight-second 1080 × 1350 turn at 24 fps. GIFs loop and stay below 9.45 MB. Rotation shows fixed coordinates.

The shared palette uses cyan, mint, lavender, blue, yellow and orange. Colors recur in large assemblies. Protein ribbons use Mol* geometry, with Metal rendering and FFmpeg encoding. The three coarse particle views are cutaways. Long, narrow structures use near-axial views. Each image is framed independently.

