NETSECOPS — research paper submission revision

Install: Back up your local research_paper folder. Extract this ZIP into the project root, replacing only research_paper/main.tex, main-references.tex and main.pdf. Existing shared files and appendix remain unchanged. If missing, restore shared from research_paper_repaired.zip first.
Build in PowerShell: cd D:\Downloads\Project\research_paper; tectonic main.tex
Tested with pdfLaTeX, not Tectonic. Seven pages, 25 cited references, no undefined citations/references or overfull boxes in final main build.

Changes: author names/order/emails preserved from GitHub, compact shared affiliation; quantitative abstract; research gap and contributions; integrated eight previously added references; added 2025 IEEE Access paper (DOI 10.1109/ACCESS.2025.3569609); qualitative comparison table; pseudocode of existing method; parameter rationale; prototype scope; future work. Existing experimental values and shared assets unchanged. Bibliography ordered by first citation. The earlier repaired local ZIP was used as the build base because direct GitHub download into the build environment was unavailable; current GitHub manuscript and bibliography were inspected through browsing and author/reference updates carried over.

Before submission: confirm author order, names, affiliations and contribution with guide; verify raw experiment logs/scripts and all citations (some recent reference metadata was only corroborated by indexed records, not full text); check similarity and chosen venue rules, page count, supplementary material and anonymization; verify any AI disclosure requirements. No independent reproduction or plagiarism check was performed. No implementation changes.

Suggested AI disclosure draft (adapt to venue and actual author use): The authors used OpenAI ChatGPT to assist with manuscript editing, LaTeX source recovery, and literature organization. The authors are responsible for verifying the accuracy of the text, citations, and reported results. Only submit this statement after the authors confirm it accurately reflects their use; disclose other AI assistance as required.
