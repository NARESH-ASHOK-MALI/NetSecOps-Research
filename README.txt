Research paper recovery
Extract both research_paper and shared into the same parent directory.
From PowerShell in research_paper, run:
  tectonic main.tex
  tectonic appendix.tex
Both sources were compiled successfully twice with pdfLaTeX in the recovery environment; Tectonic was not available for testing here.
All 11 missing shared inputs were restored as LaTeX wrappers around vector PDF crops of the original figures/tables. These preserve displayed results but are not editable TikZ or tabular source. Bibliographies use the original generated bibliography content in main-references.tex and appendix-references.tex, not a reconstructed BibTeX database. Original PDFs are included separately. The existing figure generator still requires its original external dataset. Project report dependencies are not repaired by this archive.
