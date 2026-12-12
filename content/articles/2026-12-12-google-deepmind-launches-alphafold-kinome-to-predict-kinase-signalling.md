---
title: Google DeepMind launches AlphaFold Kinome to predict kinase signalling in cells
slug: 2026-12-12-google-deepmind-launches-alphafold-kinome-to-predict-kinase-signalling
date: '2026-12-12T09:41:27Z'
summary: Google DeepMind has introduced AlphaFold Kinome, a model built on AlphaFold
  3 that predicts which kinases switch proteins on and off. Predictions are being
  released in the AlphaFold Database for non-commercial research.
tags:
- Google
why_it_matters: Researchers studying cell signalling, including in disease such as
  cancer, may be able to shortlist candidate kinases with confidence scores before
  running costly lab tests.
sources:
- name: Google DeepMind
  url: https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/
  title: 'AlphaFold Kinome: Mapping the internal wiring of the cell'
ai_drafted: true
---

Google DeepMind has introduced AlphaFold Kinome, a model that predicts how kinases, the cell's signalling enzymes, add phosphate tags to proteins to coordinate cellular responses.

Working with EMBL's European Bioinformatics Institute (EMBL-EBI), DeepMind is releasing more than 150 million kinase signalling predictions across six species: humans and five model organisms. These are available in the AlphaFold Database at no cost for non-commercial research. A science skill for Google Antigravity is also being released.

According to DeepMind, for more than 95% of known protein phosphate sites across species, scientists do not know which kinase is responsible. Confirming this usually requires time-consuming wet-lab assays.

In DeepMind's own tests on unseen human sites, a known kinase typically appeared in the top 12 predictions, compared with the top 33 for wet-lab peptide screens. The company said this could cut the typical shortlist of candidates a biologist needs to test by nearly two-thirds.

Each prediction comes with confidence measures. A "site trust score" sorts sites into five tiers, and low-trust sites are flagged for abstention rather than a weak guess.

DeepMind said the model was trained only on human and mouse data but predicted signalling in the fission yeast Schizosaccharomyces pombe. It said predictions were tested in living yeast cells in collaboration with Sir Paul Nurse's laboratory at the Francis Crick Institute, which showed rapid loss of phosphate tags on previously unlinked targets after an essential kinase was switched off.

These results are DeepMind's own. The wider claims have not been independently verified in the sources provided.
