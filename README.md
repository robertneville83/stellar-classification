# stellar-classification
An old college project I partially reconstructed for conservation purposes.
This is a first semester data analytics project I did for college (2023) where we were tasked with basic mathematical analysis.  I decided to analyse a 9000+ entry dataset from the SIMBAD astronomical archive, focusing on solitary stars and star-like objects within 100.3 light years.  I was able to use cluster analysis to confirm the existance of trends within the data, and was able to interpolate classifications for about 3/4 of objects with missing data, bringing the total classification rate from about 70% to 92%.
Unfortunately, most of this project, barring an early version of the cleaned dataset, a fragment of the cleaning code, and the final report, have been lost over time.  I did what I could to quickly reconstruct everything that I could in Jupyter.
The attached report contains additional information.  The dataset was downloaded sequentially from SIMBAD, then it was cleaned using Python and Excel.  A transformation step was then used to convert the raw data into a more usable form (apparent to absolute magnitudes, ra dec distance to x y z, etc), but the original data and pandas-based conversion programs have been lost.
I hope some insights can still be gained from what I was able to recover and reconstruct.
BRN
