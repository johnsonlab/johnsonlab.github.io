---
permalink: /
<<<<<<< HEAD
title: "Johnson Lab"
excerpt: "About me"
=======
title: "Academic Pages is a ready-to-fork GitHub Pages template for academic personal websites"
>>>>>>> academicpages/master
author_profile: true
redirect_from:
  - /about/
  - /about.html
---

<<<<<<< HEAD
## [CU-Anschutz School of Medicine Website](http://www.ucdenver.edu/academics/colleges/medicalschool/departments/obgyn/Divisions/reprosciences/faculty/Pages/Johnson-Josh,-PhD.aspx)

Our laboratory is part of the Division of Reproductive Sciences and the Division of Reproductive Endocrinology within the Department of Obstetrics and Gynecology at the University of Colorado Anschutz Medical Campus in Aurora, Colorado. Our overall goal is to improve the health and well-being of women. In one central project, we are investigating mechanisms that lead to accelerated female reproductive aging, which can manifest when ovarian function ceases early in life relative to the expected time of menopause. Our group is focused on mechanisms that control primordial follicle growth activation (PFGA). The reason for this focus is that the rate of loss of the primordial reserve of follicles determines whether a woman will experience a 'normal' duration of ovarian function, or instead, face primary ovarian insufficiency (POI) where ovarian function ceases before the age of 40.

Approximately 1 in 250 women will experience POI prior to age 35, and 1 in 100 prior to age 40, An additional 5% of women experience ovarian failure between 40 and 45 years, outside the definition of POI. In combination, the cost of POI to individuals and to society is extraordinarily high. If afflicted with POI, women can face decades of increased risk for these problems of aging and their treatment limitations. Further characterizing the mechanism(s) that drive PFGA and thus ovarian aging will fill major gaps in our understanding of this critical biological process. This may lead to future interventions to slow ovarian aging and improve the health of women.

=======
This is the front page of a website that is powered by the [Academic Pages template](https://github.com/academicpages/academicpages.github.io) and hosted on GitHub pages. [GitHub pages](https://pages.github.com) is a free service in which websites are built and hosted from code and data stored in a GitHub repository, automatically updating when a new commit is made to the repository. This template was forked from the [Minimal Mistakes Jekyll Theme](https://mmistakes.github.io/minimal-mistakes/) created by Michael Rose, and then extended to support the kinds of content that academics have: publications, talks, teaching, a portfolio, blog posts, and a dynamically-generated CV. You can fork [this template](https://github.com/academicpages/academicpages.github.io) right now, modify the configuration and markdown files, add your own PDFs and other content, and have your own site for free, with no ads!

A data-driven personal website
======
Like many other Jekyll-based GitHub Pages templates, Academic Pages makes you separate the website's content from its form. The content & metadata of your website are in structured markdown files, while various other files constitute the theme, specifying how to transform that content & metadata into HTML pages. You keep these various markdown (.md), YAML (.yml), HTML, and CSS files in a public GitHub repository. Each time you commit and push an update to the repository, the [GitHub pages](https://pages.github.com/) service creates static HTML pages based on these files, which are hosted on GitHub's servers free of charge.

Many of the features of dynamic content management systems (like Wordpress) can be achieved in this fashion, using a fraction of the computational resources and with far less vulnerability to hacking and DDoSing. You can also modify the theme to your heart's content without touching the content of your site. If you get to a point where you've broken something in Jekyll/HTML/CSS beyond repair, your markdown files describing your talks, publications, etc. are safe. You can rollback the changes or even delete the repository and start over - just be sure to save the markdown files! Finally, you can also write scripts that process the structured data on the site, such as [this one](https://github.com/academicpages/academicpages.github.io/blob/master/talkmap.ipynb) that analyzes metadata in pages about talks to display [a map of every location you've given a talk](https://academicpages.github.io/talkmap.html).

Getting started
======
1. Register a GitHub account if you don't have one and confirm your e-mail (required!)
1. Fork [this template](https://github.com/academicpages/academicpages.github.io) by clicking the "Use this template" button in the top right. 
1. Go to the repository's settings (rightmost item in the tabs that start with "Code", should be below "Unwatch"). Rename the repository "[your GitHub username].github.io", which will also be your website's URL.
1. Set site-wide configuration and create content & metadata (see below -- also see [this set of diffs](http://archive.is/3TPas) showing what files were changed to set up [an example site](https://getorg-testacct.github.io) for a user with the username "getorg-testacct")
1. Upload any files (like PDFs, .zip files, etc.) to the files/ directory. They will appear at https://[your GitHub username].github.io/files/example.pdf.  
1. Check status by going to the repository settings, in the "GitHub pages" section
>>>>>>> academicpages/master

<!--060122-->
### New Publication(s), January 2024!

We have an ongoing collaboration with [Dr. Sean Lawley](https://www.math.utah.edu/~lawley/) of the Department of Mathematics at the University of Utah and [Dr. Jay Emerson](http://www.stat.yale.edu/~jay/) of the Yale University Department of Statistics and Data Science. In exciting news, [a brand-new paper is now available in *Science Advances*](https://www.science.org/doi/10.1126/sciadv.adj4490) where we show that identical modeling conditions of human primordial follicle behavior give rise to both the menopausal transition distribution (menstrual cycles become irregular by 7 days) and the age at natural menopause distribution(menstrual cycles cease) in women.

Another paper where we apply the model to a clinical/translational scenario is under embargo until January 19th...watch this space!

<<<<<<< HEAD
Earlier recent publications in this area are: 1. ["Recapitulating Human Ovarian Aging Using Random Walks" in PeerJ](https://doi.org/10.7717/peerj.13941), 2.  ["Why is there an 'oversupply' of human ovarian follicles in newborn girls?" in Biology of Reproduction](https://academic.oup.com/biolreprod/advance-article-abstract/doi/10.1093/biolre/ioad022/7043190) and 3. ["Slowest first passage times, redundancy, and menopause timing" in the Journal of Mathematical Biology](https://doi.org/10.1007/s00285-023-01921-9). The last of these is very mathematics-intensive, but the paper has some information for the interested reproductive biology audience!
=======
The repository includes [a set of Jupyter notebooks](https://github.com/academicpages/academicpages.github.io/tree/master/markdown_generator
) that converts a CSV containing structured data about talks or presentations into individual markdown files that will be properly formatted for the Academic Pages template. The sample CSVs in that directory are the ones I used to create my own personal website at stuartgeiger.com. My usual workflow is that I keep a spreadsheet of my publications and talks, then run the code in these notebooks to generate the markdown files, then commit and push them to the GitHub repository.
>>>>>>> academicpages/master

It is very well known that newborn girls can have upwards of a million primordial follicles, but of that large number, only a few thousand should be needed to keep adult ovarian function going, and only around 500 will likely ever ovulate an egg. If the mechanism that controls primordial follicle growth activation is stochastic, or "random," the large numbers of follicles early in life can keep a steady supply of growing follicles for decades! Experimental data is needed to further probe this question but the mathematical analysis is a great first step.

These papers draw upon our prior work that identified the [Integrated Stress Response pathway as a regulator of the cell cycle in ovarian follicles](https://doi.org/10.1093/molehr/gaab050), and modeled dormant primordial ovarian follicles as undergoing random walks versus a threshold of growth. Remarkably, simulating hundreds of thousands of primordial follicles in this way recapitulates **both** the known pattern of follicle loss during aging, and also, the distribution that women undergo menopause. New insights are working their way through our pipeline with implications for ovarian physiology and perhaps, with some clinical implications for ovarian aging! Two papers in this area are currently under peer review, very excited to get back reviewer comments!

<!--EASTER EGG: if you send an email to:

    johnsonlab AT proton DOT me

with "SIM" in the subject line, we'll send you unique results of a random walk simulation of ovarian aging, using the R code developed for our paper, and run just for you.-->

## Background: How random is ovarian aging?

For some general background, here's a [blog post](https://johnsonlab.github.io/year-archive/) for a more general audience [here](https://johnsonlab.github.io/blog-post-25/). The post puts our recent work into context with several excellent "historical" publications, and argues that ovarian aging may arise as an ["emergent behavior"](https://en.wikipedia.org/wiki/Emergence) that results from the action of individual primordial ovarian follicles. Is the mammalian ovary ["a non-trivial, emergent, self-organizing system, with limited adaptive capacity?"](https://peerj.com/articles/13941/?td=bl) Publications in this area are discussed below:

## Female Pelvic Floor

In a collaborative project with Dr. Kathleen Connell of the CU-AMC Division of Urogynecology and Pelvic Floor Surgery, we are also investigating mechanisms that lead to the degeneration of pelvic floor support structures. We are focused on the cell and tissue biology of pelvic floor ligaments, as well as their biomechanical properties. Our goals here are to uncover preventative strategies to lessen the incidence of pelvic floor organ prolapse, and also reduce the recurrence of the condition. [Dr. David Orlicky of the CU-Anschutz Department of Pathology led recent collaborative studies where we evaluated steroid hormone receptor expression in uterosacral ligament specimens.](https://link.springer.com/article/10.1007/s43032-023-01283-z)

<!--### Black History Month 2023, Interview with *SSR Reflects*

Last, it was a pleasure to visit with [Dr. Dawit Tesfaye](https://vetmedbiosci.colostate.edu/bms/directory/member/?id=40599) of Colorado State University to discuss my background and some of my (Josh's) experiences that led me here. That interview transcript is provided [here](https://www.ssr.org/news-events/ssr-reflects/meet-dr-joshua-johnson).-->

<!--Our research focuses on the control of oocyte (egg) number inside the ovary, primarily in mammals, but also in the fruit fly model organism. We are currently focused on mechanisms that support oocyte quality--the ability to give rise to a healthy offspring--and those that lead to oocyte loss. Oocyte loss occurs due to 'normal' aging, and can be accelerated in the context of human premature ovarian failure (POF). Many critical measures of health and well-being are compromised when ovaries fail. Our primary mission is thus to better understand mechanisms that control oocyte number so we can better support women's health.-->

------
<<<<<<< HEAD

<!--
Configuring this website:
------
More info about configuring academicpages can be found in [the guide](https://academicpages.github.io/markdown/). The [guides for the Minimal Mistakes theme](https://mmistakes.github.io/minimal-mistakes/docs/configuration/) (which this theme was forked from) might also be helpful.-->

<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-QESH1MSYCC"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());

  gtag('config', 'G-QESH1MSYCC');
</script>
=======
More info about configuring Academic Pages can be found in [the guide](https://academicpages.github.io/markdown/), the [growing wiki](https://github.com/academicpages/academicpages.github.io/wiki), and you can always [ask a question on GitHub](https://github.com/academicpages/academicpages.github.io/discussions). The [guides for the Minimal Mistakes theme](https://mmistakes.github.io/minimal-mistakes/docs/configuration/) (which this theme was forked from) might also be helpful.
>>>>>>> academicpages/master
