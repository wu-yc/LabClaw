# Third-party notices

Many LabClaw skills come from other open-source projects. They keep the license of the project they come from. The `license` field inside a `SKILL.md` often names the license of the software that the skill teaches, not of the skill text.

For each skill below, the text in LabClaw matched a version in the original repository. The scripts, references and templates next to it come from that same version, unless noted under "Changes".

| Project | Skills | License |
|---------|-------:|---------|
| [K-Dense-AI/claude-scientific-skills](https://github.com/K-Dense-AI/claude-scientific-skills) | 121 | [MIT, Copyright (c) 2025 K-Dense Inc.](licenses/K-Dense-MIT.txt) |
| [mims-harvard/ToolUniverse](https://github.com/mims-harvard/ToolUniverse) | 54 | [Apache-2.0, Copyright 2025 ToolUniverse team](licenses/ToolUniverse-Apache-2.0.txt) |
| [yorkeccak/scientific-skills](https://github.com/yorkeccak/scientific-skills) | 13 | [MIT, Copyright (c) 2026 Valyu AI](licenses/Valyu-MIT.txt) |
| [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) | 1 | [MIT, Copyright (c) 2026 Affaan Mustafa](licenses/everything-claude-code-MIT.txt) |

## Skills from claude-scientific-skills

`bio/alphafold-database`, `bio/anndata`, `bio/arboreto`, `bio/benchling-integration`, `bio/biomni`, `bio/biopython`, `bio/brenda-database`, `bio/cellxgene-census`, `bio/clinpgx-database`, `bio/cobrapy`, `bio/cosmic-database`, `bio/deeptools`, `bio/dnanexus-integration`, `bio/ena-database`, `bio/ensembl-database`, `bio/esm`, `bio/etetoolkit`, `bio/flowio`, `bio/geniml`, `bio/gget`, `bio/gtars`, `bio/histolab`, `bio/hypogenic`, `bio/kegg-database`, `bio/labarchive-integration`, `bio/lamindb`, `bio/latchbio-integration`, `bio/matchms`, `bio/metabolomics-workbench-database`, `bio/omero-integration`, `bio/opentrons-integration`, `bio/pathml`, `bio/protocolsio-integration`, `bio/pydeseq2`, `bio/pylabrobot`, `bio/pyopenms`, `bio/pysam`, `bio/reactome-database`, `bio/scanpy`, `bio/scikit-bio`, `bio/scvi-tools`, `bio/string-database`, `bio/umap-learn`, `bio/uniprot-database`, `general/aeon`, `general/dask`, `general/exploratory-data-analysis`, `general/geopandas`, `general/get-available-resources`, `general/hypothesis-generation`, `general/latex-posters`, `general/markitdown`, `general/matlab`, `general/networkx`, `general/peer-review`, `general/polars`, `general/pptx-posters`, `general/pymc`, `general/pymoo`, `general/pytorch-lightning`, `general/scholar-evaluation`, `general/scientific-brainstorming`, `general/scientific-critical-thinking`, `general/scientific-slides`, `general/scikit-learn`, `general/scikit-survival`, `general/shap`, `general/statistical-analysis`, `general/statsmodels`, `general/sympy`, `general/transformers`, `general/vaex`, `general/venue-templates`, `general/zarr-python`, `literature/biorxiv-database`, `literature/bioservices`, `literature/citation-management`, `literature/clinicaltrials-database`, `literature/clinvar-database`, `literature/gene-database`, `literature/geo-database`, `literature/gwas-database`, `literature/hmdb-database`, `literature/literature-review`, `literature/openalex-database`, `literature/pdb-database`, `literature/perplexity-search`, `literature/pubmed-database`, `literature/research-grants`, `literature/research-lookup`, `literature/scientific-writing`, `literature/uspto-database`, `med/clinical-decision-support`, `med/clinical-reports`, `med/iso-13485-certification`, `med/neurokit2`, `med/neuropixels-analysis`, `med/pydicom`, `med/pyhealth`, `med/treatment-plans`, `pharma/adaptyv`, `pharma/chembl-database`, `pharma/datamol`, `pharma/deepchem`, `pharma/diffdock`, `pharma/drugbank-database`, `pharma/fda-database`, `pharma/medchem`, `pharma/molfeat`, `pharma/opentargets-database`, `pharma/pubchem-database`, `pharma/pytdc`, `pharma/rdkit`, `pharma/rowan`, `pharma/torch-geometric`, `pharma/torchdrug`, `pharma/zinc-database`, `visualization/matplotlib`, `visualization/plotly`, `visualization/scientific-visualization`, `visualization/seaborn`

`literature/citation-management` and `literature/scientific-writing` were shortened by LabClaw.

## Skills from ToolUniverse

`bio/tooluniverse-crispr-screen-analysis`, `bio/tooluniverse-epigenomics`, `bio/tooluniverse-expression-data-retrieval`, `bio/tooluniverse-gene-enrichment`, `bio/tooluniverse-gwas-drug-discovery`, `bio/tooluniverse-gwas-finemapping`, `bio/tooluniverse-gwas-snp-interpretation`, `bio/tooluniverse-gwas-study-explorer`, `bio/tooluniverse-gwas-trait-to-gene`, `bio/tooluniverse-immune-repertoire-analysis`, `bio/tooluniverse-metabolomics`, `bio/tooluniverse-metabolomics-analysis`, `bio/tooluniverse-multi-omics-integration`, `bio/tooluniverse-multiomic-disease-characterization`, `bio/tooluniverse-phylogenetics`, `bio/tooluniverse-polygenic-risk-score`, `bio/tooluniverse-protein-interactions`, `bio/tooluniverse-protein-structure-retrieval`, `bio/tooluniverse-proteomics-analysis`, `bio/tooluniverse-rnaseq-deseq2`, `bio/tooluniverse-sequence-retrieval`, `bio/tooluniverse-single-cell`, `bio/tooluniverse-spatial-omics-analysis`, `bio/tooluniverse-spatial-transcriptomics`, `bio/tooluniverse-structural-variant-analysis`, `bio/tooluniverse-systems-biology`, `bio/tooluniverse-variant-analysis`, `bio/tooluniverse-variant-interpretation`, `general/tooluniverse-statistical-modeling`, `literature/tooluniverse-literature-deep-research`, `med/tooluniverse-cancer-variant-interpretation`, `med/tooluniverse-clinical-guidelines`, `med/tooluniverse-clinical-trial-design`, `med/tooluniverse-clinical-trial-matching`, `med/tooluniverse-disease-research`, `med/tooluniverse-image-analysis`, `med/tooluniverse-immunotherapy-response-prediction`, `med/tooluniverse-infectious-disease`, `med/tooluniverse-precision-medicine-stratification`, `med/tooluniverse-precision-oncology`, `med/tooluniverse-rare-disease-diagnosis`, `pharma/tooluniverse-adverse-event-detection`, `pharma/tooluniverse-antibody-engineering`, `pharma/tooluniverse-binder-discovery`, `pharma/tooluniverse-chemical-compound-retrieval`, `pharma/tooluniverse-chemical-safety`, `pharma/tooluniverse-drug-drug-interaction`, `pharma/tooluniverse-drug-repurposing`, `pharma/tooluniverse-drug-research`, `pharma/tooluniverse-drug-target-validation`, `pharma/tooluniverse-network-pharmacology`, `pharma/tooluniverse-pharmacovigilance`, `pharma/tooluniverse-protein-therapeutic-design`, `pharma/tooluniverse-target-research`

## Skills from yorkeccak/scientific-skills

`literature/arxiv-search`, `literature/biomedical-search`, `literature/biorxiv-search`, `literature/clinical-trials-search`, `literature/literature-search`, `literature/medrxiv-search`, `literature/patents-search`, `literature/pubmed-search`, `pharma/chembl-search`, `pharma/drug-discovery-search`, `pharma/drug-labels-search`, `pharma/drugbank-search`, `pharma/open-targets-search`

## Skill from everything-claude-code

`general/article-writing`

## Changes

LabClaw changed these files after copying them:

- **Paths to missing files** were corrected or removed in `general/pptx-posters`, `general/scientific-slides`, `general/venue-templates`, `literature/research-grants`, `med/neuropixels-analysis`, `pharma/fda-database`, `pharma/torch-geometric`, `visualization/plotly`, `bio/tooluniverse-gene-enrichment`, `pharma/tooluniverse-drug-repurposing` and `pharma/tooluniverse-network-pharmacology`.
- **Names and descriptions** were corrected in `general/pymc`, `bio/tooluniverse-protein-interactions`, `bio/tooluniverse-single-cell` and `bio/tooluniverse-variant-analysis`. `pharma/torch_geometric` became `pharma/torch-geometric`.
- **Script lookup** was changed in the 13 skills from yorkeccak/scientific-skills.
- **A syntax error** was fixed in `bio/brenda-database/scripts/brenda_queries.py`.
- **`generate_schematic.py` and `generate_schematic_ai.py`** were copied from the `scientific-schematics` skill of claude-scientific-skills into the 15 skills that call them.

## Origin not recorded

The origin of these skills is not recorded in this repository: `bio/bioinformatics`, `general/fair-data`, `general/patent-drafting`, `general/pptx-generation`, `general/protocol-writing`, `general/regulatory-submission`, `general/reproducibility-checklist`, `general/science-communication`, `general/scientific-diagram-generation`, `general/statistics`, `general/visualization`, `general/writing`, `literature/academic-literature-search`, `literature/literature`, `literature/review-writing`, `med/clinical`, `pharma/chemistry`.
