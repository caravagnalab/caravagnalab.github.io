<!-- Generated from content/software/catalog.json. -->
```{=html}
<section class="tool-catalog" aria-label="Software catalogue">
<div class="tool-controls" hidden>
<label>Find a tool <input type="search" id="tool-query" placeholder="Name, topic or method"></label>
<label>Topic <select id="tool-topic"><option value="">All topics</option><option value="agent-based-modeling">agent based modeling</option><option value="bioinformatics">bioinformatics</option><option value="clonal-evolution">clonal evolution</option><option value="clustering">clustering</option><option value="copy-number-variations">copy number variations</option><option value="differential-expression">differential expression</option><option value="gene-therapy">gene therapy</option><option value="germline-mutations">germline mutations</option><option value="high-performance-computing">high performance computing</option><option value="mutational-signatures">mutational signatures</option><option value="phylogenetic-trees">phylogenetic trees</option><option value="plasticity">plasticity</option><option value="population-genetics">population genetics</option><option value="single-cell">single cell</option><option value="somatic-mutations">somatic mutations</option><option value="subclonal-deconvolution">subclonal deconvolution</option><option value="survival-analysis">survival analysis</option><option value="timing-analysis">timing analysis</option><option value="tumour-growth">tumour growth</option></select></label>
</div>
<div class="tool-summary"><p id="tool-count" role="status">19 tools</p><p id="tool-data">Repository data from the saved GitHub catalogue</p></div>
<div id="tool-list">
<article class="tool-entry" data-name="revolver" data-topics="clustering phylogenetic-trees survival-analysis">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/revolver.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>revolver</h2>
<p>Implements the statistical framework described in Caravagna et al. (2018) &lt;doi:10.1038/s41592-018-0108-x&gt; for inferring repeated evolutionary trajectories of cancer from multi-region tumour sequencing data. Given a cohort of patients with phylogenetic trees, the package fits a probabilistic model of repeated evolution, clusters patients by shared trajectories, and provides tools for visualisation and jackknife-based stability assessment.</p>
<ul class="tool-topics" aria-label="Topics"><li>clustering</li><li>phylogenetic trees</li><li>survival analysis</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/revolver/">Documentation</a><a href="https://github.com/caravagnalab/revolver">GitHub</a><a href="https://doi.org/10.1038/s41592-018-0108-x">Paper <span>Nature Methods · 2018</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">68</span> stars · <span data-metric="forks_count">26</span> forks</p>
<p>License not declared</p>
<p><a href="https://github.com/caravagnalab/revolver/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="mobster" data-topics="clustering population-genetics subclonal-deconvolution">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/mobster.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>mobster</h2>
<p>MOBSTER is a package that implements a statistical model for tumour subclonal deconvolution which combines Dirichlet mixtures with distributions predicted by theoretical population genetics. The model implemented is a parametric (finite) mixture with multiple Beta components, and one Pareto power law tail. Beta components capture mutations that rise up in frequency by positive selection, and the Pareto tail models alleles resulting from neutral, intra-clone, evolutionary dynamics.</p>
<ul class="tool-topics" aria-label="Topics"><li>clustering</li><li>population genetics</li><li>subclonal deconvolution</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/mobster/">Documentation</a><a href="https://github.com/caravagnalab/mobster">GitHub</a><a href="https://doi.org/10.1038/s41588-020-0675-5">Paper <span>Nature Genetics · 2020</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">36</span> stars · <span data-metric="forks_count">9</span> forks</p>
<p>GPL-3.0</p>
<p><a href="https://github.com/caravagnalab/mobster/issues"><span data-metric="open_issues_count">3</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="cnaqc" data-topics="bioinformatics copy-number-variations somatic-mutations">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/CNAqc.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>CNAqc</h2>
<p>CNAqc assesses allele-specific copy-number calls, somatic mutations and tumour purity estimates from bulk cancer sequencing data. It compares observed somatic variant allele frequencies with the peaks expected under clonal and subclonal copy-number models. The package provides quality scores and diagnostic plots, and estimates cancer cell fractions for individual mutations together with their uncertainty.</p>
<ul class="tool-topics" aria-label="Topics"><li>bioinformatics</li><li>copy number variations</li><li>somatic mutations</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/CNAqc/">Documentation</a><a href="https://github.com/caravagnalab/CNAqc">GitHub</a><a href="https://doi.org/10.1186/s13059-024-03170-5">Paper <span>Genome Biology · 2024</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">26</span> stars · <span data-metric="forks_count">9</span> forks</p>
<p>GPL-3.0</p>
<p><a href="https://github.com/caravagnalab/CNAqc/issues"><span data-metric="open_issues_count">6</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="devil" data-topics="differential-expression single-cell">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/devil.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>devil</h2>
<p>devil identifies differentially expressed genes in single-cell and single-nucleus RNA sequencing studies. It fits cell-level generalised linear models with cluster-robust covariance estimates to account for dependencies in multi-patient, multi-sample and repeated-measures designs. Variational inference and optional GPU acceleration support analyses at atlas scale, where both the number of cells and the computational cost can be substantial.</p>
<ul class="tool-topics" aria-label="Topics"><li>differential expression</li><li>single cell</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/devil/">Documentation</a><a href="https://github.com/caravagnalab/devil">GitHub</a><a href="https://doi.org/10.1038/s41467-026-74451-9">Paper <span>Nature Communications · 2026</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">15</span> stars · <span data-metric="forks_count">2</span> forks</p>
<p>License not declared</p>
<p><a href="https://github.com/caravagnalab/devil/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="rcongas" data-topics="clustering copy-number-variations single-cell">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/rcongas.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>rcongas</h2>
<p>Rcongas provides an R interface to CONGAS+, a probabilistic model for inferring copy-number alterations and tumour subclones from single-cell RNA or ATAC sequencing data. The model can also incorporate bulk DNA sequencing information. The package provides functions to prepare single- cell data, fit the model and visualise inferred copy-number profiles and cell assignments in R.</p>
<ul class="tool-topics" aria-label="Topics"><li>clustering</li><li>copy number variations</li><li>single cell</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/rcongas/">Documentation</a><a href="https://github.com/caravagnalab/rcongas">GitHub</a><a href="https://doi.org/10.1101/2023.04.01.535197">Paper <span>bioRxiv · 2023</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">12</span> stars · <span data-metric="forks_count">2</span> forks</p>
<p>GPL-3.0</p>
<p><a href="https://github.com/caravagnalab/rcongas/issues"><span data-metric="open_issues_count">4</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="bmix" data-topics="clustering subclonal-deconvolution">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/BMix.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>BMix</h2>
<p>BMix provides univariate Binomial and Beta-Binomial mixture models. BMix fits mixtures by maximum likelihood via the Expectation Maximization algorithm. Model selection for the number of mixture components is by the Integrated Classification Likelihood, an extension of the Bayesian Information Criterion that accounts for the entropy of the latent variables.</p>
<ul class="tool-topics" aria-label="Topics"><li>clustering</li><li>subclonal deconvolution</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/BMix/">Documentation</a><a href="https://github.com/caravagnalab/BMix">GitHub</a><a href="https://www.nature.com/articles/s41588-020-0675-5">Paper <span>Nature Genetics · 2020</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">6</span> stars · <span data-metric="forks_count">0</span> forks</p>
<p>GPL-3.0</p>
<p><a href="https://github.com/caravagnalab/BMix/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="ctree" data-topics="phylogenetic-trees somatic-mutations subclonal-deconvolution">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/ctree.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>ctree</h2>
<p>ctree reconstructs tumour clone trees from clusters of cancer cell fractions estimated by subclonal deconvolution of bulk sequencing data. It uses measurements from one or more biopsies to identify plausible ancestry relationships among tumour clones. The package provides routines to generate, visualise and summarise clone trees for studies of tumour evolution.</p>
<ul class="tool-topics" aria-label="Topics"><li>phylogenetic trees</li><li>somatic mutations</li><li>subclonal deconvolution</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/ctree/">Documentation</a><a href="https://github.com/caravagnalab/ctree">GitHub</a><a href="https://doi.org/10.1038/s41592-018-0108-x">Paper <span>Nature Methods · 2018</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">6</span> stars · <span data-metric="forks_count">2</span> forks</p>
<p>License not declared</p>
<p><a href="https://github.com/caravagnalab/ctree/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="tinc" data-topics="bioinformatics germline-mutations somatic-mutations">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/TINC.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>TINC</h2>
<p>TINC estimates tumour-in-normal contamination and tumour purity from bulk sequencing of paired tumour and normal samples. It uses somatic variant read counts to quantify the tumour signal in each sample. These estimates help flag cases in which tumour DNA in the matched normal may cause genuine somatic mutations to be filtered out during variant calling.</p>
<ul class="tool-topics" aria-label="Topics"><li>bioinformatics</li><li>germline mutations</li><li>somatic mutations</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/TINC/">Documentation</a><a href="https://github.com/caravagnalab/TINC">GitHub</a><a href="https://doi.org/10.1038/s41467-023-44158-2">Paper <span>Nature Communications · 2024</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">6</span> stars · <span data-metric="forks_count">3</span> forks</p>
<p>License not declared</p>
<p><a href="https://github.com/caravagnalab/TINC/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="incommon" data-topics="copy-number-variations somatic-mutations survival-analysis">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/INCOMMON.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>INCOMMON</h2>
<p>Implements the statistical framework described in Calonaci et al. (2026) &lt;doi:10.1038/s41588-026-02666-z&gt; to infer mutation copy number and multiplicity directly from tumour-only clinical targeted sequencing data, without requiring matched normal samples. This information is used to derive gene mutant dosage, an emergent property of the interplay between somatic mutations and copy-number alterations that is overlooked by standard binary mutant/wild-type models. The package provides functions to stratify patients by mutant dosage of oncogenes and tumour suppressor genes, and to identify biomarkers of prognosis and metastatic tropism.</p>
<ul class="tool-topics" aria-label="Topics"><li>copy number variations</li><li>somatic mutations</li><li>survival analysis</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/INCOMMON/">Documentation</a><a href="https://github.com/caravagnalab/INCOMMON">GitHub</a><a href="https://doi.org/10.1038/s41588-026-02666-z">Paper <span>Nature Genetics · 2026</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">2</span> stars · <span data-metric="forks_count">1</span> forks</p>
<p>License not declared</p>
<p><a href="https://github.com/caravagnalab/INCOMMON/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="bipod" data-topics="population-genetics tumour-growth">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/biPOD.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>biPOD</h2>
<p>biPOD estimates how cell populations grow and decline from longitudinal measurements of population size. It infers growth rates across time intervals and can identify when those rates change. Models for mixtures of treatment-sensitive and resistant cells estimate their separate dynamics, helping characterise changes in population composition between treatment and relapse.</p>
<ul class="tool-topics" aria-label="Topics"><li>population genetics</li><li>tumour growth</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/biPOD/">Documentation</a><a href="https://github.com/caravagnalab/biPOD">GitHub</a><a href="https://doi.org/10.1101/2024.12.30.630757">Paper <span>bioRxiv · 2025</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">0</span> stars · <span data-metric="forks_count">0</span> forks</p>
<p>GPL-3.0</p>
<p><a href="https://github.com/caravagnalab/biPOD/issues"><span data-metric="open_issues_count">1</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="bascule" data-topics="clustering mutational-signatures survival-analysis">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/bascule.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>bascule</h2>
<p>BASCULE estimates known and de novo mutational signatures from cancer cohorts across multiple mutation types. It uses Bayesian non-negative matrix factorisation to fit exposures to signatures in a reference catalogue and identify additional signatures supported by the data. The model also groups samples by their joint exposure patterns across mutation types.</p>
<ul class="tool-topics" aria-label="Topics"><li>clustering</li><li>mutational signatures</li><li>survival analysis</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/bascule/">Documentation</a><a href="https://github.com/caravagnalab/bascule">GitHub</a><a href="https://doi.org/10.1186/s13059-025-03835-9">Paper <span>Genome Biology · 2025</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">1</span> stars · <span data-metric="forks_count">1</span> forks</p>
<p>GPL-3.0</p>
<p><a href="https://github.com/caravagnalab/bascule/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="lineagt" data-topics="gene-therapy population-genetics subclonal-deconvolution">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/lineaGT.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>lineaGT</h2>
<p>lineaGT reconstructs cell lineages after gene therapy from longitudinal measurements of vector integration sites and somatic mutations. It groups integration sites to identify populations descended from the same haematopoietic stem cell and uses somatic mutations to resolve subpopulations within those clones. The R package exposes the inference routines in pyLineaGT and provides functions for data handling and visualisation.</p>
<ul class="tool-topics" aria-label="Topics"><li>gene therapy</li><li>population genetics</li><li>subclonal deconvolution</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/lineaGT/">Documentation</a><a href="https://github.com/caravagnalab/lineaGT">GitHub</a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">1</span> stars · <span data-metric="forks_count">0</span> forks</p>
<p>GPL-3.0</p>
<p><a href="https://github.com/caravagnalab/lineaGT/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="easypar" data-topics="high-performance-computing">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/easypar.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>easypar</h2>
<p>easypar runs repeated calls to an R function in parallel across a collection of inputs. It supports local execution with the foreach and doParallel backends and can generate array jobs for cluster execution. This lets users run the same analysis function across many samples or parameter settings using a local machine or a computing cluster.</p>
<ul class="tool-topics" aria-label="Topics"><li>high performance computing</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/easypar/">Documentation</a><a href="https://github.com/caravagnalab/easypar">GitHub</a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">2</span> stars · <span data-metric="forks_count">0</span> forks</p>
<p>GPL-3.0</p>
<p><a href="https://github.com/caravagnalab/easypar/issues"><span data-metric="open_issues_count">2</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="mtree" data-topics="phylogenetic-trees somatic-mutations subclonal-deconvolution">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/mtree.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>mtree</h2>
<p>mtree reconstructs tumour mutation trees from binary profiles that record which somatic alterations are present across sampled regions. The model can use point mutations, copy-number alterations or other binary features, including those derived from targeted sequencing panels. The package provides functions to generate, visualise and summarise trees for studies of the order of somatic events.</p>
<ul class="tool-topics" aria-label="Topics"><li>phylogenetic trees</li><li>somatic mutations</li><li>subclonal deconvolution</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/mtree/">Documentation</a><a href="https://github.com/caravagnalab/mtree">GitHub</a><a href="https://www.nature.com/articles/s41592-018-0108-x">Paper <span>Nature Methods · 2018</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">2</span> stars · <span data-metric="forks_count">0</span> forks</p>
<p>License not declared</p>
<p><a href="https://github.com/caravagnalab/mtree/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="ticktack" data-topics="copy-number-variations somatic-mutations timing-analysis">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/tickTack.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>tickTack</h2>
<p>tickTack estimates the timing of simple copy-number alterations during tumour evolution. It uses the mutational signal in affected segments to time individual events and provides a hierarchical analysis to group segments that may have undergone copy-number change together. The package also provides simulation routines for exploring timing estimates across different event configurations.</p>
<ul class="tool-topics" aria-label="Topics"><li>copy number variations</li><li>somatic mutations</li><li>timing analysis</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/tickTack/">Documentation</a><a href="https://github.com/caravagnalab/tickTack">GitHub</a><a href="https://doi.org/10.1101/2025.03.31.646456">Paper <span>bioRxiv · 2025</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">0</span> stars · <span data-metric="forks_count">0</span> forks</p>
<p>License not declared</p>
<p><a href="https://github.com/caravagnalab/tickTack/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="process" data-topics="agent-based-modeling population-genetics">
<div class="tool-mark" aria-hidden="true"><span>PR</span></div>
<div class="tool-content">
<h2>ProCESS</h2>
<p>ProCESS simulates tumour evolution in space through an R interface to the CLONES simulator. It models the growth of distinct mutant populations, epigenetic state changes and driver mutations introduced at specified times. Users can sample the simulated tissue, generate sequencing data and visualise the resulting spatial and clonal patterns.</p>
<ul class="tool-topics" aria-label="Topics"><li>agent based modeling</li><li>population genetics</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/ProCESS/latest/">Documentation</a><a href="https://github.com/caravagnalab/ProCESS">GitHub</a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">4</span> stars · <span data-metric="forks_count">1</span> forks</p>
<p>GPL-3.0</p>
<p><a href="https://github.com/caravagnalab/ProCESS/issues"><span data-metric="open_issues_count">15</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="viber" data-topics="clustering subclonal-deconvolution">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/VIBER.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>VIBER</h2>
<p>Implements the variational Bayesian framework described in Caravagna et al. (2020) &lt;doi:10.1038/s41588-020-0675-5&gt; to fit multi-variate Binomial mixture models. The statistical model is semi-parametric and fitted by a variational mean-field approximation to the model posterior. Mixture components are Binomial distributions that can model multi-dimensional count data, for instance sequencing read counts in cancer genomics. The package provides functions to fit and visualise clustering results.</p>
<ul class="tool-topics" aria-label="Topics"><li>clustering</li><li>subclonal deconvolution</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/VIBER/">Documentation</a><a href="https://github.com/caravagnalab/VIBER">GitHub</a><a href="https://doi.org/10.1038/s41588-020-0675-5">Paper <span>Nature Genetics · 2020</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">3</span> stars · <span data-metric="forks_count">2</span> forks</p>
<p>License not declared</p>
<p><a href="https://github.com/caravagnalab/VIBER/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="tumourevo" data-topics="bioinformatics copy-number-variations somatic-mutations subclonal-deconvolution">
<div class="tool-mark" aria-hidden="true"><span>TU</span></div>
<div class="tool-content">
<h2>tumourevo</h2>
<p>A Nextflow pipeline for analysing tumour clonal evolution from whole-genome sequencing data.</p>
<ul class="tool-topics" aria-label="Topics"><li>bioinformatics</li><li>copy number variations</li><li>somatic mutations</li><li>subclonal deconvolution</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://github.com/caravagnalab/tumourevo#readme">README</a><a href="https://github.com/caravagnalab/tumourevo">GitHub</a><a href="https://doi.org/10.1038/s41587-020-0439-x">Paper <span>Nature Biotechnology · 2020</span></a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">0</span> stars · <span data-metric="forks_count">1</span> forks</p>
<p>MIT</p>
<p><a href="https://github.com/caravagnalab/tumourevo/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>

<article class="tool-entry" data-name="pepi" data-topics="clonal-evolution plasticity population-genetics">
<div class="tool-mark" aria-hidden="true"><img src="assets/software-logos/PEPI.png" alt="" loading="lazy"></div>
<div class="tool-content">
<h2>PEPI</h2>
<p>PEPI models epigenetic dynamics using genomic data and cell counts from populations sorted by epigenetic state. For sequencing data, it uses a latent branching process to relate somatic variant allele frequencies to cell ancestry and epigenetic state. For longitudinal cell counts, it estimates population growth and switching dynamics between epigenetic states.</p>
<ul class="tool-topics" aria-label="Topics"><li>clonal evolution</li><li>plasticity</li><li>population genetics</li></ul>
<div class="tool-links"><a class="tool-docs" href="https://caravagnalab.github.io/PEPI/">Documentation</a><a href="https://github.com/caravagnalab/PEPI">GitHub</a></div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">0</span> stars · <span data-metric="forks_count">0</span> forks</p>
<p>License not declared</p>
<p><a href="https://github.com/caravagnalab/PEPI/issues"><span data-metric="open_issues_count">0</span> open issues</a></p>
</div>
</article>
</div>
</section>
```
