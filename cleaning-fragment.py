#The only remaining fragment of my cleaning code.  This is a very early draft, and the data cleaning process
#was done with a mix of manual/excel-based techniques and programs like this.  Unfortunately the original data
#that this was applied to was lost, so I am only posting it here for conservation purposes.

import pandas as pd
import numpy as np
pd.set_option('display.max_rows', 20)


#Import, remove header.
raw_50ly = pd.read_excel(r'C:\Users\Brad\Desktop\50ly.xlsx')
raw_50ly = raw_50ly.drop([0])

#Column 1 is entry #, 6 is parallax, 10-14 are magnitudes, 17 is references.

raw_50ly['Column1'] = pd.to_numeric(raw_50ly['Column1'],errors='coerce')
raw_50ly['Column6'] = pd.to_numeric(raw_50ly['Column6'],errors='coerce')
raw_50ly['Column10'] = pd.to_numeric(raw_50ly['Column10'],errors='coerce')
raw_50ly['Column11'] = pd.to_numeric(raw_50ly['Column11'],errors='coerce')
raw_50ly['Column12'] = pd.to_numeric(raw_50ly['Column12'],errors='coerce')
raw_50ly['Column13'] = pd.to_numeric(raw_50ly['Column13'],errors='coerce')
raw_50ly['Column14'] = pd.to_numeric(raw_50ly['Column14'],errors='coerce')
raw_50ly['Column17'] = pd.to_numeric(raw_50ly['Column17'],errors='coerce')

#Sort by parallax, descending.  So closest objects come first.

raw_50ly = raw_50ly.sort_values(by='Column6', ascending=False)

#Delete objects that aren't:
#   -stars
#   -stellar remnants
#   -brown dwarfs
#   -sub-brown dwarfs/free floating planets?

#Basically, this is done to keep planets and whatever other garbage out.
#SIMBAD's data classification system is really weird so I will just remove
#known tags for non-stellar objects as I find them.

#Identifier tags are stored in column 3.

raw_50ly  = raw_50ly.drop(raw_50ly[(raw_50ly['Column3'] == 'Pl?')].index)
raw_50ly  = raw_50ly.drop(raw_50ly[(raw_50ly['Column3'] == 'Pl ')].index)

#Now drop uncomfirmed data with only 1 reference.

raw_50ly  = raw_50ly.drop(raw_50ly[(raw_50ly['Column17'] <= 1)].index)

#Add a classification to each object.  Each has a 3 character desitnation, sourced from SIMBAD.

raw_50ly['Column3'] = raw_50ly['Column3'].replace('*  ','Star')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('** ','Binary or Multiple Star System')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('PM*','High Proper Motion Star')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('Er*','Variable Star (Eruptive)')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('WD?','White Dwarf (Candidate)')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('WD*','White Dwarf')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('BD?','Brown Dwarf (Candidate)')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('BD*','Brown Dwarf')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('BY*','Variable Star (BY Draconis)')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('LM*','Low Mass Star')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('SB*','Spectroscopic Binary')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('EB*','Eclipsing Binary')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('CV*','Cataclysmic Binary')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('RG*','Red Giant')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('RS*','Variable Star (RS Canum Venaticorum)')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('dS*','Variable Star (Delta Scuti)')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('TT*','Variable Star (T Tauri)')
raw_50ly['Column3'] = raw_50ly['Column3'].replace('Pe*','Peculiar Star')


raw_50ly_shape = raw_50ly.shape

#How the hell do we filter out multiple star systems - SIMBAD has NO standardized way of sorting them.
#This is my best attempt

isMultiple = np.zeros([raw_50ly_shape[0]])
for n in range(0,raw_50ly_shape[0]): #Multiple star system test, automated.  A second manual test will be done after.
    if raw_50ly.iloc[n,1].rstrip(" ")[-1] == 'A' or raw_50ly.iloc[n,1].rstrip(" ")[-1] == 'B' or raw_50ly.iloc[n,1].rstrip(" ")[-1] == 'C' or raw_50ly.iloc[n,1].rstrip(" ")[-1] == 'D':
    #python try not to be ridiculously finnicky challenge (impossible). finds if the star has an
    #A/B/C/D designation - meaning its in a binary, but catalogued seperately in SIMBAD.
    #Thank god capalla with its A B H L designation is stored as a single object in SIMBAD...
        isMultiple[n-1] = 1
    elif "Binary" in raw_50ly.iloc[n,2]: #Checks to see if the system is catalogued specifically as a binary
        isMultiple[n-1] = 1
    elif np.sum(raw_50ly['Column2'].str.count(raw_50ly.iloc[n,1].rstrip(" ").replace("*",""))) > 1:
        isMultiple[n-1] = 1
    elif "* " in raw_50ly.iloc[n,1] and isMultiple[n-1] != 1: #Flag stars with companions/planets for manual revision!
        isMultiple[n-1] = -1
    else:
        isMultiple[n-1] = 0
#This catches the majority of cases but some slip through the cracks and must be added in manually.
#Also some mistakes occur - example is Ross 104 falsely flagged as a trinary with Ross 1041 and 1047!
manualMultiple = np.array([1,20,25,26,27,28,30,64,120,178]) - 2
manualSingle = np.array([17,31,34,39,53,68,75,81,103,110,123,125,127,143,144,154,160,188,197]) - 2
isMultiple[manualMultiple] = 1
isMultiple[manualSingle] = 0

results =  open(r'C:\Users\Brad\Desktop\star_results.txt', 'w')

for m in range(0,raw_50ly_shape[0]):
    ra = 15 * float(raw_50ly['Column4'].iloc[m].split()[0]) + 1/60 * float(raw_50ly['Column4'].iloc[m].split()[1]) + 1/3600 * float(raw_50ly['Column4'].iloc[m].split()[2])
    dec = float(raw_50ly['Column4'].iloc[m].split()[3]) + 1/60 * float(raw_50ly['Column4'].iloc[m].split()[4]) + 1/3600 * float(raw_50ly['Column4'].iloc[m].split()[5])
    name = raw_50ly.iloc[m,1].rstrip(" ").replace("V* ","").replace("* ","").replace("NAME ","")
    results.write(repr(isMultiple[m-1])+" ; "+ name +" ; " + raw_50ly.iloc[m,2] +" ; "  + str(ra) + " ; " + str(dec) + "\n")

#raw_50ly_shape[0] Pe*
#RS*
#dS*\
    
    
#Duplicates to remove:
#V2215 Oph

#TODO: expand the "searching" of identical strings to encompass the entire dataset.  Case study: gamma virginis is over 100 entries away from B.
