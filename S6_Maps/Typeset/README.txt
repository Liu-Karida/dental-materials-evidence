Figures 1–8

The TeX files use the numbering in the review. Compiled publication plates are supplied separately.
Work on a separate copy. Run python -B compose.py from this folder to regenerate Fig_01.tex through Fig_08.tex. Run XeLaTeX on each source from this directory with Arial installed. Keep all relative paths intact. Font and TeX versions can affect rendering.

Excel_values.csv contains arithmetic checks for 42 material contrasts. The script checks these against the arm means. The data folder holds the plotting inputs. See ../Credits.tsv for ownership and licensing of the source panels.

For the separate black-and-white print set, run python -B S6_Maps/draw.py --print from the root of a working copy. This export requires Tectonic and Poppler's pdftoppm on PATH and the Arial font family. It compiles temporary copies with distinct gray levels for plot categories and uses grayscale TIFF output for print. Source panel files, plotted values and coordinates are unchanged. Retain the color files for the online edition, especially for the channel labels in Figure 3c and histology in Figure 8d. The print export writes Figure_01_BW.tif through Figure_08_BW.tif to S6_Maps/plates.
