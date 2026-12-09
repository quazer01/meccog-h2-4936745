import openpyxl, sys
wb=openpyxl.load_workbook(sys.argv[1])
ws=wb['Submission']
H2="In some types of non-Alzheimer's, non-aged human brain cells, for example astrocytes, APOE4 causes impaired ARF6-related recycling of receptors between the cell surface and the endosome, compared with APOE3."
ws['A2']=H2
paper=lambda doi,pmid,pid:[None,doi,'PubMed published',pmid,pid]+[None]*14
def f(fid,desc,quote,summ,rel,system,loc,es,esp,p,pp,n,np_,cls,stren):
    return [None,None,None,None,fid,desc,quote,summ,rel,system,loc,es,esp,p,pp,n,np_,cls,stren]
rows=[
 paper('10.1523/JNEUROSCI.1400-19.2019','31641056','P1'),
 f('P1.F1','APOE4 primary astrocytes contain more ARF6 protein than APOE3 astrocytes; ARF6 is the GTPase that controls ABCA1 recycling and, when high, traps ABCA1 in endosomes.',
   'We found greater protein levels of ARF6 in ApoE4 primary astrocytes compared with ApoE3 primary astrocytes',
   '(APOE3 -> APOE4) -> (more ARF6 protein in astrocytes -> ARF6-dependent recycling altered)','0.75',
   'Primary astrocytes from human APOE3- and APOE4-targeted-replacement (knock-in) mice; Western blot densitometry. Caveat: mouse astrocytes expressing human APOE, not primary human astrocytes; ARF6 level is a surrogate for recycling.',
   'Fig 1H-I','N/A','not_found_in_source','<0.001','visual_only','3','printed_in_text','3','3 moderate'),
 f('P1.F2','Plasma-membrane ABCA1 protein (isolated membrane fraction) is significantly lower in APOE4 than APOE3 primary astrocytes, consistent with impaired return of ABCA1 to the cell surface.',
   'membrane ABCA1 levels were significantly lower in ApoE4 primary astrocytes compared with ApoE3',
   '(APOE3 -> APOE4) -> (less ABCA1 at the cell surface in astrocytes)','0.7',
   'Primary astrocytes from human APOE3- and APOE4-TR mice; plasma-membrane protein fractionation + Western blot densitometry. Caveat: steady-state membrane level is a surrogate for recycling; mouse cells.',
   'Fig 1D, Fig 1F','N/A','not_found_in_source','<0.001','visual_only','3','printed_in_text','3','3 moderate'),
 f('P1.F3','Recombinant ApoE4 (vs ApoE3) shifts the receptor ABCA1 toward LAMP2+ late endosomes and away from Rab11+ recycling endosomes, i.e. less ABCA1 enters the recycling route back to the surface.',
   'Greater colocalization of ABCA1 with the late endosome marker LAMP2 and lower colocalization with the recycling endosome marker Rab11 were observed in cells treated with rApoE4 compared with rApoE3',
   '(APOE3 -> APOE4) -> (ABCA1 held in LAMP2+ late endosomes, less in Rab11+ recycling endosomes)','0.65',
   'HeLa cells expressing GFP-ABCA1 treated with recombinant ApoE3 vs ApoE4; confocal colocalization with LAMP2 and Rab11. Caveat: reporter cell line, not brain cells.',
   'Fig 2A-D','N/A','not_found_in_source','<0.001','visual_only','N/A','not_found_in_source','3','3 moderate'),
 f('P1.F4','In APOE4 primary astrocytes, ARF6 knockdown by siRNA significantly increases ABCA1-mediated cholesterol efflux at 4 h and 24 h, linking the APOE4 defect to ARF6.',
   'Knockdown of ARF6 by siRNA resulted in significant increase',
   '(less ARF6 in APOE4 astrocytes) -> (more ABCA1-mediated cholesterol efflux) [ARF6 dependence of the APOE4 phenotype]','0.55',
   'Primary astrocytes from human APOE4-TR mice; ARF6 siRNA knockdown (Western blot check) and cholesterol efflux assay at 4 h and 24 h. Caveat: no APOE3 comparison in this experiment; efflux is a surrogate for ABCA1 recycling.',
   'Fig 3C-E','N/A','not_found_in_source','N/A','ambiguous_panel','N/A','not_found_in_source','4','4 weak'),
 paper('10.1073/pnas.0914984107','20547867','P2'),
 f('P2.F1','ApoE4, but not ApoE2 or ApoE3, reduces the surface level of the recycling receptor Apoer2 on neurons by sequestering it (with NMDA and AMPA receptors) in intracellular compartments.',
   'ApoE4 reduces neuronal surface expression of Apoer2, a dual function receptor for ApoE and for Reelin',
   '(APOE3 -> APOE4) -> (less Apoer2 at the neuronal surface, receptor retained inside the cell)','0.6',
   'Primary embryonic cortical neurons from wild-type mice treated with HDL-like ApoE2/E3/E4 lipoproteins secreted by HEK293 cells (3 ug/mL, 15 min); surface Apoer2 compared with untreated control. Caveat: mouse neurons, not human astrocytes; ARF6 not tested.',
   'Fig 1B','N/A','not_found_in_source','N/A','ambiguous_panel','4','printed_in_text','3','3 moderate'),
 f('P2.F2','In a recycling assay, more ApoE4 than the other isoforms stays inside neurons over time after uptake, consistent with an ApoE4-specific block in endosome-to-surface recycling.',
   'Substantially more ApoE4 was retained in intracellular compartments at all time points',
   '(APOE3 -> APOE4) -> (ApoE4 retained intracellularly -> slower recycling with its receptor)','0.5',
   'Primary mouse cortical neurons treated with ApoE isoform lipoproteins; recycling time course of internalized ApoE. Caveat: measures the ligand ApoE, not the receptor; not quantified; ARF6 not tested.',
   'Fig 1A','qualitative','visual_only','N/A','not_found_in_source','N/A','not_found_in_source','3','4 weak'),
]
for i,r in enumerate(rows):
    for j,v in enumerate(r):
        ws.cell(row=3+i,column=1+j,value=v)
m=wb['Method']
for k,v in {1:'4936745',2:'Prin Phakanon',3:'wasin.phak@mail.kmutt.ac.th',4:'N/A',5:'N/A',6:'both',7:'claude-opus-5-5'}.items():
    m.cell(row=k,column=2,value=v)
wb.save(sys.argv[2])
