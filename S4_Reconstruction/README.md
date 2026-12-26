# S4. Reconstruction and numerical checks

The release model, checks of reported rates and verification script document the numerical reconstructions. The script checks inputs and calculations.

[Modeled_release.tsv](Modeled_release.tsv) contains the predictions. [Rate_check.tsv](Rate_check.tsv) compares the rates. [verify.py](verify.py) checks the archived inputs and calculations.

[Review methods and author statement](../README.md#review-methods-and-author-statement)

Figure 6a and Modeled_release.tsv use the published fitted rate constants in original Figure 3C of [53]. The annotations are derived half-lives, ln(2)/k. [Rate sensitivity](Rate_sensitivity.tsv) compares 12-hour predictions with the earlier calculation from rounded half-lives. These are deterministic calculations, with no empirical prediction bands.

For [4], recovery from arm means is 100 times one minus the final mean divided by the initial mean. The difference of 21.45 percentage points is an arithmetic check. The manuscript gives the published recovery difference of 20.7 points. The original paired measurements are unavailable.
