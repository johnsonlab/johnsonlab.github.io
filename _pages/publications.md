---
layout: archive
title: "Publications"
hide_title: true   # the page opens with "What's New"; "Publications" is a heading below it
permalink: /publications/
author_profile: true
---

## What's New

**Ovarian aging.** We continue to model human primordial follicle behavior with [Dr. Sean Lawley](https://www.math.utah.edu/~lawley/) of the Department of Mathematics at the University of Utah and [Dr. Jay Emerson](http://www.stat.yale.edu/~jay/) of the Yale University Department of Statistics and Data Science. In [*Science Advances*](https://www.science.org/doi/10.1126/sciadv.adj4490) we showed that identical modeling conditions give rise to both the menopausal transition distribution (menstrual cycles become irregular by 7 days) and the age at natural menopause distribution (menstrual cycles cease) in women. We then applied the model to a clinical/translational scenario, delaying menopause with planned tissue cryopreservation and autologous transplantation, in the [*American Journal of Obstetrics and Gynecology*](https://doi.org/10.1016/j.ajog.2023.12.037), and modeled the extension of ovarian function after therapeutic targeting of the primordial follicle reserve in [*Human Reproduction Update*](https://doi.org/10.1093/humupd/dmaf009). Further papers with Dr. Nanette Santoro appear in the [*Bulletin of Mathematical Biology*](https://doi.org/10.1007/s11538-025-01481-7) and [*Menopause*](https://doi.org/10.1097/gme.0000000000002590) (with Drs. Lawley and Sammel as well), and a comment, ["The Laissez-Faire Ovary"](https://doi.org/10.5281/zenodo.22025906), is available as a preprint on Zenodo. This work follows our earlier papers on [random-walk modeling of ovarian aging in *PeerJ*](https://doi.org/10.7717/peerj.13941), the [apparent "oversupply" of human ovarian follicles in *Biology of Reproduction*](https://academic.oup.com/biolreprod/advance-article-abstract/doi/10.1093/biolre/ioad022/7043190) and [first passage times and menopause timing in the *Journal of Mathematical Biology*](https://doi.org/10.1007/s00285-023-01921-9). The last of these is very mathematics-intensive, but the paper has some information for the interested reproductive biology audience!

**Collaborations.** We have also contributed to recent studies with colleagues, including [stochasticity in aging processes, from worms to humans, in *GeroScience*](https://doi.org/10.1007/s11357-025-01673-y); [cell-penetrating peptide nanogels for urinary tract infections in *Nanomedicine: NBM*](https://doi.org/10.1016/j.nano.2025.102812), the cover and feature article of its April 2025 issue; [solutions to ovarian reserve damage during ovarian tissue cryopreservation and transplantation in *Fertility & Sterility Reviews*](https://doi.org/10.1016/j.fertnstert.2024.08.330); [the first Physics in Aging Biology Workshop in *Aging Biology*](https://doi.org/10.59368/agingbio.20250042); [cathepsin B and mutagenesis at high population density in *Nature Communications*](https://doi.org/10.1038/s41467-026-72521-6); and pelvic floor studies in [*Acta Biomaterialia*](https://doi.org/10.1016/j.actbio.2025.07.003), [*BMC Women's Health*](https://doi.org/10.1186/s12905-026-04273-w) and the [*International Urogynecology Journal*](https://doi.org/10.1007/s00192-026-06789-z). Two more are in press: one in *Frontiers in Microbiology* on estradiol and urinary tract infection, and one in *Nature Reviews Endocrinology* on the ovarian "hallmarks of aging".

## Publications

{% if author.googlescholar %}
  You can find my full list of articles on <u><a href="{{author.googlescholar}}">my Google Scholar profile</a>.</u>
{% endif %}

{% include base_path %}

{% for post in site.publications reversed %}
  {% include archive-single.html %}
{% endfor %}

