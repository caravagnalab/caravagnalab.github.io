::: {.intro-grid}
::: {.intro-text}
<h1>Cancer Data Science Lab</h1>

[University of Trieste, Italy]{.affiliation}

<p class="lede">We develop computational tools and AI methods to study how tumours evolve and respond to treatment, with the aim of improving precision cancer medicine.</p>

[<i class="bi bi-diagram-3" aria-hidden="true"></i> Research programme](research.qmd){.primary} [<i class="bi bi-people" aria-hidden="true"></i> Meet the group](people.qmd){.primary}
:::

::: {.intro-art}
<figure class="tissue-populations" id="population-demo">
<div class="figure-switch" role="group" aria-label="Figure view" hidden>
<button type="button" data-figure="0" aria-pressed="true">Phylogeny</button>
<button type="button" data-figure="1" aria-pressed="false">Cell states</button>
<button type="button" data-figure="2" aria-pressed="false">Space</button>
</div>
<div class="figure-stage">
<div class="figure-slide figure-phylogeny">
<div class="tree-plate">
<canvas id="cell-tree" width="1040" height="600" role="img" aria-label="Branching cell lineages over time. The gold lineage continues beyond the treatment marker and diversifies into four descendants."></canvas>
</div>
<div class="tree-time" aria-hidden="true"><span>Before treatment</span><strong>Treatment</strong><span>Follow-up</span></div>
<div class="tree-tools" role="group" aria-label="Trace a lineage">
<button type="button" data-branch="A" aria-pressed="false"><span></span>A</button>
<button type="button" data-branch="B" aria-pressed="false"><span></span>B</button>
<button type="button" data-branch="C" aria-pressed="false"><span></span>Resistance</button>
</div>
<p class="tree-hint" aria-live="polite">Select a cell or a lineage to trace its ancestry.</p>
</div>
<div class="figure-slide figure-cell-states" hidden>
<div class="tree-plate cell-state-plate">
<canvas id="cell-state-map" width="1040" height="600" role="img" aria-label="Each point represents a cell. Nearby points have similar gene expression. Colours identify clones."></canvas>
</div>
<div class="cell-state-controls">
<div class="cell-modality" role="group" aria-label="Molecular measurement">
<button type="button" data-modality="rna" aria-pressed="true" aria-controls="cell-state-map">RNA</button>
<button type="button" data-modality="chromatin" aria-pressed="false" aria-controls="cell-state-map">Chromatin</button>
</div>
<span id="cell-measure">Gene expression</span>
</div>
<div class="tree-tools cell-clones" role="group" aria-label="Highlight a clone">
<button type="button" data-clone="A" aria-label="Highlight clone A" aria-pressed="false"><span></span>A</button>
<button type="button" data-clone="B" aria-label="Highlight clone B" aria-pressed="false"><span></span>B</button>
<button type="button" data-clone="C" aria-label="Highlight the resistant clone C" aria-pressed="false"><span></span>Resistance</button>
</div>
<p class="tree-hint" id="cell-state-note" aria-live="polite">Switch measurements to see how the same cells regroup. Colours identify clones.</p>
</div>
<div class="figure-slide figure-space" hidden>
<div class="tissue-plate">
<img src="assets/tissue-populations.webp" width="1260" height="840" alt="Tissue map with blue, violet and gold cell populations.">
<div class="population-spotlight" aria-hidden="true"></div>
<button type="button" class="population-pin population-a" data-population="A" aria-label="Explore population A, blue" aria-pressed="false" aria-controls="population-trend" hidden>A</button>
<button type="button" class="population-pin population-b" data-population="B" aria-label="Explore population B, violet" aria-pressed="false" aria-controls="population-trend" hidden>B</button>
<button type="button" class="population-pin population-c" data-population="C" aria-label="Explore population C, gold" aria-pressed="false" aria-controls="population-trend" hidden>C</button>
</div>
<div class="space-details">
<div class="figure-caption">
<p class="population-hint" hidden>Select a population to see how its share changes over time.</p>
</div>
<div id="population-trend" class="population-trend" hidden>
<div class="population-trend-heading">
<div>
<strong id="population-title"></strong>
<p>Share of cells</p>
</div>
<button class="population-reset" type="button">Reset</button>
</div>
<ol class="population-bars"></ol>
<p class="visually-hidden" role="status" id="population-announcement"></p>
</div>
</div>
</div>
</div>
</figure>
<script src="assets/population-demo.js" defer></script>
:::
:::

::: {.perspectives}

## Our research

<fieldset class="lens-selector">
<legend class="visually-hidden">Choose a research perspective</legend>
<input id="lens-methods" type="radio" name="research-perspective" value="methods" checked>
<label for="lens-methods">Computational</label>
<input id="lens-biology" type="radio" name="research-perspective" value="biology">
<label for="lens-biology">Biology and Clinical Research</label>
</fieldset>

::::: {.lens-stage}
::: {.lens-methods}
::: {.lens-layout}
::: {.lens-copy}
We develop machine learning methods, statistical models and algorithms to reconstruct tumour evolution from genomic data. We combine **probabilistic modelling, population genetics and statistical physics** to infer clonal structure and evolutionary trajectories from noisy, incomplete measurements.

Our work spans **bulk, single-cell, spatial and long-read sequencing**. We build methods that integrate these measurements, distinguish biological variation from technical noise and quantify uncertainty in what we infer. We release many of these methods as open-source software.
:::

::: {.lens-art}
![](assets/computational-sketch.webp){fig-alt="Hand-drawn icons showing a data matrix, stochastic trajectories and an evolutionary tree."}
:::
:::
:::

::: {.lens-biology}
::: {.lens-layout}
::: {.lens-copy}
We work with molecular biologists and clinicians to understand **how tumours progress, adapt to treatment and relapse**. We analyse patient samples collected over time or from different tumour regions to trace which cell populations expand or persist.

By combining **genetic, epigenetic and transcriptional measurements**, we study how clonal selection and cell-state plasticity shape treatment response. We contribute to study design and use the analysis to formulate hypotheses that can be tested experimentally or in independent patient cohorts.
:::

::: {.lens-art}
![](assets/biology-clinical-sketch.webp){fig-alt="Hand-drawn icons showing a microscope, tumour cells and sample vials."}
:::
:::
:::
:::::
:::

{{< include /includes/home-news.md >}}
