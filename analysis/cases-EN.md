# Molecular structure case notes

[中文](cases-ZH.md) · [Interactive atlas](https://llm4bio.github.io/blog/llm-build-molecule-structures/)

## 01  MariTide · AMG 133

Mixed or simplified model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 has no native input for the two seven-bead tethers used here. The illustrative Lys341 anchors also differ from the engineered E384C sites reported for AMG 133, so this assembly cannot establish the drug’s actual reach.

**Background**  MariTide couples GIPR blockade to GLP-1R activation for weight management.

**Challenge**  The Fab–GIPR structure leaves the membrane orientation and the reach of the attached peptides toward GLP-1R unresolved.

**Model and scope**  The GIPR ectodomain is paired with a reconstructed antibody. Two proxy peptides from 7KI0 are linked by beads. The Lys341 anchor and peptide chemistry are assumptions.

**Evidence and limitations**  6DKJ supports the Fab interface. The discovery paper identifies conjugate 28 with engineered E384C and a (G₄S)₃K linker, so the Lys341 proxy here illustrates architecture only.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-01) · [Files](../Relaxed/01_MariTide) · [Research article](https://doi.org/10.1021/acs.jmedchem.6c00032)

## 02  Semaglutide · GLP-1R

Computational model · Conformational ensembles

**What limits a direct AF3 prediction?**  AlphaFold Server omits Aib from its allowed modifications and cannot specify the custom Lys26 lipid arm. Local AF3 can encode both, but the partial WF1 coordinates in 7KI0 leave the distal lipid pose uncertain.

**Background**  Semaglutide activates GLP-1R. Its fatty diacid promotes reversible albumin binding and prolongs exposure.

**Challenge**  7KI0 resolves 30 peptide residues and only part of the modification, labeled WF1. The lipid can adopt multiple poses around Lys26.

**Model and scope**  The peptide retains Aib8 and gains Gly37. Chain X models the Lys26 side arm with two AEEA units, γ-glutamate and a C18 diacid. Its orientation is one possibility.

**Evidence and limitations**  The nearest heavy atoms of the rebuilt arm and receptor are 3.77 Å apart. This pose fits beside the receptor, but its frequency and albumin-bound orientation remain unknown.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-02) · [Files](../Relaxed/02_Semaglutide) · [Research article](https://doi.org/10.1016/j.celrep.2021.109374)

## 03  T-DM1 · Trastuzumab emtansine

Computational model · Composition

**What limits a direct AF3 prediction?**  AlphaFold Server cannot attach four custom MCC–DM1 groups at selected lysines. Local AF3 can encode a chosen isomer, but the mean drug load of 3.5 cannot identify the four sites that coexist on any one antibody.

**Background**  T-DM1 uses trastuzumab to deliver the microtubule inhibitor DM1 to HER2-positive cells.

**Challenge**  A mean drug-to-antibody ratio of 3.5 does not identify an integer load or which lysines carry payloads on the same molecule.

**Model and scope**  One DAR 4 hypothesis places MCC–DM1 on Lys329 of H, Lys169 of L, Lys343 of K and Lys169 of M. Chain A is the HER2 ectodomain. Fc glycans are omitted.

**Evidence and limitations**  All four modeled lysine–MCC bonds measure 1.348–1.351 Å, consistent with amide links. Site co-occurrence requires independent evidence from the conjugate population.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-03) · [Files](../Relaxed/03_T-DM1) · [Research article](https://doi.org/10.1021/acsomega.9b00430)

## 04  T-DXd · Trastuzumab deruxtecan

Computational model · Composition

**What limits a direct AF3 prediction?**  AlphaFold Server lacks a field for attaching eight linker–DXd groups to cysteines exposed by disulfide reduction. Local AF3 accepts ligand attachments once the chemistry is defined, while 1N8Z leaves all eight payload orientations unresolved.

**Background**  T-DXd delivers a topoisomerase I inhibitor to HER2-expressing cells through a cleavable linker.

**Challenge**  The HER2–Fab interface in 1N8Z leaves the hinge, the reduced interchain disulfides and eight mobile payloads to be specified.

**Model and scope**  Eight cysteines exposed by reduction of interchain disulfides carry linker–DXd groups. This HER2-bound DAR 8 model proposes one set of linker conformations and omits Fc glycans.

**Evidence and limitations**  The eight sulfur–carbon links measure 1.818–1.829 Å. Each site uses a separate cysteine with its former disulfide removed, while payload exposure remains pose-dependent.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-04) · [Files](../Relaxed/04_T-DXd) · [Research article](https://doi.org/10.1158/1078-0432.ccr-15-2822)

## 05  Pegcetacoplan · C3b and PEG

Mixed or simplified model · Conformational ensembles

**What limits a direct AF3 prediction?**  AF3 lacks a native representation for the 909-bead PEG joining these peptides. The C3b interface in 7BAG constrains one bound end, leaving the position of the free end and the likelihood of double occupancy uncertain.

**Background**  Pegcetacoplan inhibits complement C3 using two compstatin-derived peptides joined by PEG.

**Challenge**  The C3b complex in 7BAG constrains a local peptide interface. A flexible 40 kDa polymer permits many distances between the two ends.

**Model and scope**  Two peptides follow the CP40 binding geometry. The PEG chain uses 909 beads. Gly represents AEEA, with approximate ring closure, methylation and end groups.

**Evidence and limitations**  Peptide C comes within 2.71 Å of C3b, while peptide D stays more than 325 Å away in this pose. The structure illustrates single occupancy and leaves binding of a second target open.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-05) · [Files](../Relaxed/05_Pegcetacoplan) · [Research article](https://doi.org/10.1038/s41467-022-33003-7)

## 06  Mim8 · Denecimig

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model both antibody arms, but 7AHV and 7AHU give separate interfaces and no shared membrane orientation. The second template contains activated factor Xa, leaving the position of substrate factor X in the catalytic assembly uncertain.

**Background**  Mim8 mimics the cofactor role of factor VIIIa by bringing factor IXa and factor X together in hemophilia A.

**Challenge**  7AHV and 7AHU resolve separate arms. The latter contains activated factor Xa, leaving substrate factor X and membrane alignment unresolved.

**Model and scope**  The arms draw on separate Fab complexes. C/D and E/F represent FIXa and FXa fragments, respectively. Their relative orientation in the combined model is hypothetical.

**Evidence and limitations**  The H/L arm approaches IXa to 2.60 Å and K/M approaches Xa to 2.59 Å. These local contacts support the assembled interfaces, while catalytic alignment of IXa and X remains untested.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-06) · [Files](../Relaxed/06_Mim8) · [Research article](https://doi.org/10.1182/blood.2020010331)

## 07  BIVV001 · Efanesoctocog alfa

Mixed or simplified model · Conformational ensembles

**What limits a direct AF3 prediction?**  AF3 cannot prescribe the interpolated Cα paths used to span unresolved regions of 7KWO. The flexible XTEN segments can occupy many volumes, and the resolved factor VIII core gives limited information about their conformational distribution.

**Background**  Efanesoctocog alfa combines factor VIII with a von Willebrand factor fragment, Fc and flexible XTEN segments to extend replacement therapy in hemophilia A.

**Challenge**  The two polymer entities in 7KWO lack coordinates at 1,933 of 3,611 positions. Several unresolved regions contribute to this count.

**Model and scope**  A Cα trace uses resolved core and Fc coordinates and interpolates the missing XTEN regions. Tyr stands in for sulfated Tyr. The 7KWO model is a separate reference.

**Evidence and limitations**  Adjacent Cα sites along both reconstructed chains are 3.80–3.83 Å apart. This supports backbone continuity, while the positions of the flexible segments remain illustrative.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-07) · [Files](../Relaxed/07_BIVV001) · [Research article](https://doi.org/10.1182/blood.2020009197)

## 08  SpyTag–SpyCatcher ring

Mixed or simplified model · Covalent topology

**What limits a direct AF3 prediction?**  Local AF3 cannot explicitly require the two Lys31–Asp117 isopeptide bonds while keeping SpyTag and SpyCatcher as polymer chains. The two coarse linkers closing the ring also require a representation outside the native input format.

**Background**  SpyTag and SpyCatcher create a spontaneous isopeptide linkage that can join protein modules covalently.

**Challenge**  The public AlphaFold 3 input format cannot explicitly require a side-chain bond between the two partners while both retain polymer identities.

**Model and scope**  Two Lys31–Asp117 isopeptide bonds are retained. Two coarse linkers close the proposed assembly. The original interface is also available.

**Evidence and limitations**  The two Lys31 NZ–Asp117 CG distances are 1.3475 and 1.3483 Å, compatible with the amide geometry at the 4MLI interface. The two bead linkers leave the overall ring shape uncertain.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-08) · [Files](../Relaxed/08_SpyTag) · [Research article](https://doi.org/10.1016/j.jmb.2013.10.021)

## 09  Tirzepatide · GIPR and GLP-1R

Computational model · Conformational ensembles

**What limits a direct AF3 prediction?**  AlphaFold Server omits the Aib modification needed at positions 2 and 13 and lacks a custom Lys20 lipid attachment. Local AF3 can encode these features, while 7RBT and 7RGP leave the flexible tail and lipid poses underdetermined.

**Background**  Tirzepatide activates both GIPR and GLP-1R. The same lipidated peptide meets different receptor surfaces.

**Challenge**  The resolved cores in 7RBT and 7RGP leave a flexible C-terminal tail and much of the lipid arm unconstrained.

**Model and scope**  The GIPR and GLP-1R models extend the peptide to amidated Ser39. The C20 diacid connects to Lys20 through two AEEA units and γ-glutamate.

**Evidence and limitations**  The Lys20 NZ–arm C2 bond measures 1.35 Å in the GIPR model and 1.37 Å in the GLP-1R model. The consistent attachment permits a pose comparison, while receptor selectivity requires functional data.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-09) · [Files](../Relaxed/09_Tirzepatide) · [Research article](https://doi.org/10.1073/pnas.2116506119)

## 10  Retatrutide · Three receptors

Computational model · Conformational ensembles

**What limits a direct AF3 prediction?**  AlphaFold Server excludes Aib and 2ML from its modification list. Local AF3 can encode those residues and the Lys17 arm, but each receptor requires a separate binding model because 8YW3, 8YW4 and 8YW5 resolve different peptide segments.

**Background**  Retatrutide engages GLP-1R, GIPR and the glucagon receptor in separate binding events.

**Challenge**  The three deposits resolve different portions of the peptide. Inconsistent residue numbering would put the same chemical modification on different sites.

**Model and scope**  GLP-1R, GIPR and GCGR complexes retain 2ML13. A C20 diacid is attached at Lys17 via AEEA and γ-glutamate. The peptide ends at amidated Ser39.

**Evidence and limitations**  All three models attach the arm at Lys17. Its nearest heavy-atom distance to GLP-1R, GIPR and GCGR is 2.79, 3.20 and 2.98 Å respectively, a comparison of single poses with no potency ranking.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-10) · [Files](../Relaxed/10_Retatrutide) · [Research article](https://doi.org/10.1038/s41421-024-00700-0)

## 11  Insulin icodec

Computational model · Conformational ensembles

**What limits a direct AF3 prediction?**  AlphaFold Server cannot specify the C20 diacid and spacers attached to LysB29. Local AF3 can describe this chemistry, but 8RRP leaves the arm unresolved and cannot determine its orientations in albumin-bound and receptor-bound insulin.

**Background**  Insulin icodec uses reversible albumin binding as part of its once-weekly basal insulin design.

**Challenge**  8RRP describes B29 acylation, but the deposited coordinates leave the fatty acid arm unresolved. Albumin and the insulin receptor impose different binding environments.

**Model and scope**  The model uses insulin A and B chains and adds a C20 diacid arm at LysB29 via two AEEA units and γ-glutamate. The arm has one modeled pose.

**Evidence and limitations**  The model retains three insulin disulfides and places the LysB29 NZ–arm C2 bond at 1.37 Å. It supports inspection of the tether, while albumin pocket selection remains open.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-11) · [Files](../Relaxed/11_Icodec) · [Research article](https://doi.org/10.1021/acs.jmedchem.1c00257)

## 12  Insulin degludec · Multihexamers

Computational model · Large assemblies

**What limits a direct AF3 prediction?**  AF3 can accept multiple insulin chains, but its inputs do not impose the 4AJX lattice translation used to repeat three hexamers. Only two acyl arms per hexamer have coordinates, leaving many possible contacts between neighboring hexamers.

**Background**  Insulin degludec can form chains of hexamers that contribute to slow release after subcutaneous injection.

**Challenge**  Ligands and zinc influence assembly. Crystal packing alone leaves the length distribution of the subcutaneous depot unknown.

**Model and scope**  Three hexamers repeat along the 4AJX crystal axis. Only two resolved 16E arms per hexamer are included. The arrangement reflects the crystal lattice.

**Evidence and limitations**  The 18 insulin molecules carry 54 disulfides, consistent with three per molecule. Only six acyl arms have coordinates in the repeat, which limits conclusions about contacts between hexamers.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-12) · [Files](../Relaxed/12_Degludec) · [Research article](https://doi.org/10.1021/bi3008609)

## 13  Dulaglutide · GLP-1–Fc

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can predict the GLP-1–Fc dimer, but the glycine-rich linkers permit many opening angles. The sequences alone cannot enforce this model’s 159.6 Å separation between N-terminal Cα atoms or establish simultaneous binding to two membrane receptors.

**Background**  Dulaglutide presents two GLP-1 analogs on an Fc dimer to prolong glucose-lowering activity.

**Challenge**  The glycine-rich linkers allow many opening angles. A single GLP-1R complex cannot establish whether both arms can bind membrane receptors simultaneously.

**Model and scope**  Two 275-residue chains carry GLP-1 analogs on glycine-rich linkers. Linker conformations and domain placement are modeled. Glycans are omitted.

**Evidence and limitations**  Two interchain disulfides hold the Fc together, while the two N-terminal Cα atoms are 159.6 Å apart in this open model. That value describes one linker arrangement and leaves receptor occupancy unresolved.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-13) · [Files](../Relaxed/13_Dulaglutide) · [Research article](https://doi.org/10.2337/dc13-2761)

## 14  Efsitora alfa · Insulin–Fc

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 accepts the two 299-residue chains, but linking insulin B to A and then to Fc changes the domain geometry. The isolated insulin template cannot specify this model’s 92.7 Å separation between the two N-terminal Cα atoms.

**Background**  Insulin efsitora alfa is a basal insulin fusion designed for weekly dosing.

**Challenge**  Joining the insulin B and A segments into one chain and tethering it to Fc changes the accessible orientations relative to a free insulin template.

**Model and scope**  A 299-residue chain containing insulin B, linker, insulin A and Fc forms a homodimer. Domain orientations are modeled and glycans omitted.

**Evidence and limitations**  The two N-terminal Cα atoms are separated by 92.7 Å, and two hinge disulfides connect the Fc chains. This defines one bivalent geometry, with receptor engagement still to be tested.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-14) · [Files](../Relaxed/14_Efsitora) · [Research article](https://doi.org/10.1111/dom.14956)

## 15  Romiplostim · Four peptide modules

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model the Fc fusion sequence, but four thrombopoietin mimetics on flexible tails permit multiple arrangements. The sequence specifies module count and leaves both the selected open pose and the number of simultaneously bound MPL receptors uncertain.

**Background**  Romiplostim stimulates platelet production by activating the thrombopoietin receptor MPL.

**Challenge**  Two tandem mimetic peptides on each Fc chain create four potential binding modules. Competition for space between receptor ectodomains can limit simultaneous binding.

**Model and scope**  Each 269-residue Fc fusion chain bears two thrombopoietin mimetics. The model uses one open arrangement of the flexible tails.

**Evidence and limitations**  The Fc chains retain two hinge disulfides and the terminal Cα atoms of the two tails are 37.1 Å apart. Occupancy of all four modules would require explicit MPL interfaces.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-15) · [Files](../Relaxed/15_Romiplostim) · [Research article](https://doi.org/10.2147/dddt.s299591)

## 16  Icotrokinra · Free macrocycle

Computational model · Covalent topology

**What limits a direct AF3 prediction?**  AlphaFold Server cannot accept this custom macrocycle as a ligand. Local AF3 can encode its stereochemistry and internal disulfide in one chemical component, but the graph alone cannot identify the free conformer shown here or its IL-23R binding pose.

**Background**  Icotrokinra is an oral macrocyclic peptide that targets IL-23R to inhibit IL-23 signaling.

**Challenge**  An ordinary amino acid sequence omits noncanonical groups and stereochemical details. Even a complete chemical graph leaves the receptor-bound conformation open.

**Model and scope**  A single RDKit conformer contains an intramolecular disulfide. See the SDF for bond orders and stereochemistry. The IL-23R binding pose remains open.

**Evidence and limitations**  The modeled S–S distance is 2.06 Å and the 134 heavy atoms match the count from C₉₀H₁₂₀N₂₀O₂₂S₂. This checks ring closure and composition, while IL-23R contacts remain untested.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-16) · [Files](../Relaxed/16_Icotrokinra) · [Research article](https://doi.org/10.1038/s41598-024-67371-5)

## 17  Sacituzumab govitecan · TROP2

Computational model · Composition

**What limits a direct AF3 prediction?**  AlphaFold Server cannot attach eight CL2A–SN-38 groups to selected cysteines. Local AF3 can represent the attachments, but the two Fabs in 9PI9 lack a common Fc, leaving the single-arm binding arrangement shown here uncertain.

**Background**  Sacituzumab govitecan targets TROP2 to deliver SN-38, a topoisomerase I inhibitor.

**Challenge**  9PI9 contains two Fab fragments on a TROP2 dimer. Whether a single loaded IgG can supply both arms depends on hinge reach and flexibility.

**Model and scope**  A TROP2 ectodomain dimer accompanies the reconstructed antibody. Eight cysteines carry CL2A–SN38 groups. Payload poses and new stereocenters are illustrative.

**Evidence and limitations**  In this model H/L contacts TROP2 at 2.62 Å, whereas K/M remains at least 67.7 Å away. The structure supports a one-arm binding scenario and leaves bivalent engagement open.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-17) · [Files](../Relaxed/17_Sacituzumab-Govitecan) · [Research article](https://doi.org/10.1016/j.str.2025.11.002)

## 18  Del-desiran · AOC 1001

Mixed or simplified model · Composition

**What limits a direct AF3 prediction?**  AF3 accepts antibody and RNA sequences, but they leave the conjugation site, duplex register and loading ratio ambiguous. The five-bead bridge from a light-chain lysine to the passenger strand also lacks a native AF3 representation.

**Background**  Del-desiran uses an anti-TfR1 antibody to deliver an RNA duplex targeting DMPK in myotonic dystrophy type 1.

**Challenge**  The antibody and RNA sequences alone leave the attachment chemistry, drug loading and duplex register uncertain. TfR1 recognition and intracellular RNA targeting occur in different settings.

**Model and scope**  An 18/21-nt duplex is tethered to an antibody through a bead linker. The strand register, attachment site and ratio are hypotheses. Some bases remain unpaired.

**Evidence and limitations**  The closest RNA and antibody atoms are 9.0 Å apart with the five-bead tether in place. This separates the two components in the chosen pose, while TfR1 access and the partially paired duplex need independent checks.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-18) · [Files](../Relaxed/18_Del-desiran) · [Research article](https://doi.org/10.1056/nejmoa2407326)

## 19  Inclisiran · GalNAc–siRNA

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AlphaFold Server cannot specify this custom triantennary GalNAc linkage to the sense strand. Local AF3 can encode the ligand attachment, but aligning one branch to 9G76 leaves the number and orientation of additional ASGPR domains uncertain.

**Background**  Inclisiran lowers LDL cholesterol by silencing hepatic PCSK9. Its GalNAc groups target the hepatocyte receptor ASGPR.

**Challenge**  The 9G76 sugar-binding pocket anchors one branch. Three-way occupancy depends on the spacing and orientation of additional receptor domains.

**Model and scope**  A 21/23-nt duplex carries triantennary GalNAc on the 3′ end of the sense strand. A separate ASGPR model aligns one sugar branch to 9G76.

**Evidence and limitations**  The sense-strand O3′–P2 bond measures 1.60 Å in the free model, consistent with a phosphate linkage. The receptor view tests only one sugar alignment and leaves avidity unmeasured.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-19) · [Files](../Relaxed/19_Inclisiran) · [Research article](https://doi.org/10.3389/fphar.2023.1260921)

## 20  ¹⁷⁷Lu–PSMA-617

Computational model · Covalent topology

**What limits a direct AF3 prediction?**  AF3 can receive ligand and ion descriptions, but its input lacks explicit distance restraints for four Lu–N and four Lu–O contacts. The inhibitor in 8BOW lacks Lu coordinates, so the illustrated coordination geometry requires additional assumptions.

**Background**  ¹⁷⁷Lu–PSMA-617 directs a beta-emitting radionuclide to PSMA-expressing prostate cancer cells.

**Challenge**  The inhibitor in 8BOW lacks Lu coordinates. Adding an ion requires a choice of donor atoms and coordination geometry at the DOTA end.

**Model and scope**  A PSMA-binding head is retained. Four nitrogen and four oxygen distances constrain Lu coordination. The PDB element field records Lu, leaving isotope identity in the annotation.

**Evidence and limitations**  The four modeled Lu–O distances are about 2.35 Å and the four Lu–N distances about 2.57 Å. They reproduce the imposed restraints, leaving metal-binding energetics and dosimetry untested.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-20) · [Files](../Relaxed/20_Lu-PSMA617) · [Research article](https://doi.org/10.1056/nejmoa2107322)

## 21  Certolizumab pegol · TNF

Mixed or simplified model · Conformational ensembles

**What limits a direct AF3 prediction?**  The 5WUX structure anchors the Fab–TNF interface. AF3 cannot directly prescribe the three-bead hinge and branch point or the two 455-bead PEG paths, whose different spans affect the space available to adjacent Fabs.

**Background**  Certolizumab pegol neutralizes TNF through a Fab fragment. A branched PEG prolongs systemic exposure.

**Challenge**  5WUX defines a Fab–TNF interface. The missing hinge and motion of two long PEG arms leave the space available to adjacent Fabs uncertain.

**Model and scope**  A Fab binds a TNF trimer. Three beads approximate the missing hinge and branch point, with two PEG arms of about 20 kDa each.

**Evidence and limitations**  Both arms contain 455 repeat beads, yet their end-to-end spans are 107 and 62 Å in this pose. The difference illustrates how equal polymer masses can occupy different regions, with shielding frequency still unknown.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-21) · [Files](../Relaxed/21_Certolizumab) · [Research article](https://doi.org/10.3390/ijms18010228)

## 22  Pegfilgrastim · G-CSF

Mixed or simplified model · Conformational ensembles

**What limits a direct AF3 prediction?**  Local AF3 can represent a defined ligand attachment at the G-CSF N terminus. Its native input cannot prescribe this 455-bead PEG trajectory, and the fixed attachment site alone cannot determine how often PEG covers the receptor interface.

**Background**  Pegfilgrastim extends G-CSF exposure to support neutrophil recovery after chemotherapy.

**Challenge**  A defined N-terminal attachment fixes one end of the PEG. Its remaining segments can sweep across different areas of the G-CSF receptor interface.

**Model and scope**  A 20 kDa PEG chain is tethered to the N terminus of G-CSF. One receptor domain is retained. Each bead stands for one ethylene glycol unit.

**Evidence and limitations**  The 455 repeat beads span 65 Å from first to last. The nearest bead center is 8.36 Å from the retained receptor domain in this snapshot, so estimating coverage requires additional poses.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-22) · [Files](../Relaxed/22_Pegfilgrastim) · [Research article](https://doi.org/10.1007/s40259-015-0127-4)

## 23  Pegaspargase · Enzyme tetramer

Mixed or simplified model · Large assemblies

**What limits a direct AF3 prediction?**  AF3 can model the asparaginase tetramer. The product’s range of 69–82 PEG chains leaves the 72 chosen sites undetermined, and AF3 has no native input for the 8,208 beads that represent those chains here.

**Background**  Pegaspargase depletes asparagine in the treatment of acute lymphoblastic leukemia. Many PEG chains surround the enzyme tetramer.

**Challenge**  The product label gives approximately 69–82 PEG chains per tetramer. It leaves the particular occupied lysines and their distribution across subunits open.

**Model and scope**  The tetramer has 18 illustrative Lys attachment sites on each subunit, giving 72 PEG arms. Each run of 114 beads in chain P represents one arm.

**Evidence and limitations**  The selected 72 arms fall within that range and account for all 8,208 repeat beads. Equal loading across the four subunits is an assumption that affects predicted access to the enzyme surface.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-23) · [Files](../Relaxed/23_Pegaspargase) · [Research article](https://doi.org/10.1007/s40265-019-01120-1)

## 24  Pegvisomant · Growth hormone analog

Mixed or simplified model · Composition

**What limits a direct AF3 prediction?**  AF3 cannot infer which five lysines carry PEG from a product mass class. The growth hormone template 3HHR leaves the antagonist’s attachment pattern open, and the five coarse polymer paths here require additional modeling.

**Background**  Pegvisomant antagonizes the growth hormone receptor to reduce excess IGF-1 in acromegaly.

**Challenge**  The product contains several mass classes. The native hormone complex in 3HHR cannot specify which lysines carry PEG on an individual antagonist molecule.

**Model and scope**  The growth hormone sequence follows D05394 with one receptor copy. Five modeled PEG chains occupy Lys38, Lys115, Lys140, Lys145 and Lys158.

**Evidence and limitations**  The PEG arm at Lys38 comes within 4.9 Å of the receptor, while the other four arms stay more than 19 Å away by bead-center distance. Linker motion can change this ordering.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-24) · [Files](../Relaxed/24_Pegvisomant) · [Research article](https://doi.org/10.1007/s40618-017-0614-1)

## 25  Darbepoetin alfa · EPO glycans

Computational model · Composition

**What limits a direct AF3 prediction?**  Local AF3 can encode each glycan and its Asn linkage. The EPO sequence and 1EER interface cannot establish the five specific glycan poses shown here or the extent of branching and sialylation in a production lot.

**Background**  Darbepoetin alfa extends erythropoietin exposure through additional glycosylation and stimulates red blood cell production.

**Challenge**  The EPO–receptor structure 1EER constrains the protein interface. Glycan branching and sialylation vary across molecules at each site.

**Model and scope**  The erythropoietin variant binds two receptor chains. Man3GlcNAc2 cores occupy Asn24, 30, 38, 83 and 88. Outer branches, sialic acids and O-glycans are omitted.

**Evidence and limitations**  The five Asn–GlcNAc links measure 1.45–1.46 Å. The core at Asn24 comes within 2.61 Å of a receptor chain, and adding outer branches could change the contact surface.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-25) · [Files](../Relaxed/25_Darbepoetin) · [Research article](https://doi.org/10.1371/journal.pone.0231830)

## 26  Avalglucosidase alfa · Multivalent M6P

Mixed or simplified model · Composition

**What limits a direct AF3 prediction?**  AF3 cannot infer the occupied glycan branches from an average of about 15 M6P groups per enzyme. Local AF3 can describe defined glycans, but the ten terminal M6P beads assigned to five branches here require a separate coarse model.

**Background**  Avalglucosidase alfa replaces acid α-glucosidase in Pompe disease. Mannose 6-phosphate (M6P) promotes uptake through its receptor.

**Challenge**  The label reports about 15 M6P groups per enzyme on average. The 5KZW scaffold leaves their site-specific distribution and receptor accessibility open.

**Model and scope**  Five visible glycans carry illustrative branches with ten terminal M6P beads. The Asn882–NAG1013 link is restored. Other modifications are omitted.

**Evidence and limitations**  The restored Asn882–GlcNAc bond measures 1.46 Å. Five illustrative branches present ten M6P heads, below the product mean, so this model covers a subset of possible modifications.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-26) · [Files](../Relaxed/26_Avalglucosidase) · [Research article](https://doi.org/10.1016/j.nmd.2018.12.004)

## 27  Asymmetric Fc glycosylation

Computational model · Composition

**What limits a direct AF3 prediction?**  Local AF3 can assign different glycans to each Fc chain. Identical heavy-chain sequences cannot determine which Asn297 retains nine sugars and which carries seven, or how frequently that pairing occurs in a sample.

**Background**  IgG Fc glycans influence interactions with Fcγ receptors. The two heavy chains can carry different glycans.

**Challenge**  1E4K fixes a receptor-bound orientation. The prevalence of each left–right glycan combination requires measurements that preserve the pairing of the two chains.

**Model and scope**  A receptor accompanies the Fc dimer. Chain D retains nine sugars. Removal of two terminal sugars from chain E creates one asymmetric glycoform.

**Evidence and limitations**  Both Asn297–GlcNAc links measure about 1.45 Å. The shorter glycan E comes closer to the receptor than D in this pose (2.96 versus 6.46 Å), showing why chain position matters when interpreting proximity.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-27) · [Files](../Relaxed/27_Fc-Glycans) · [Research article](https://doi.org/10.1038/35018508)

## 28  Emicizumab · FIXa × FX

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model the free antibody with its two distinct heavy chains and shared light chain. Its input cannot enforce a particular hinge opening that would align FIXa and FX on a phospholipid surface.

**Background**  Emicizumab helps restore clotting in hemophilia A by bringing activated factor IX and factor X together.

**Challenge**  The two targets are known. The epitopes and the orientation of the factors on a phospholipid surface determine whether the antibody can support catalysis.

**Model and scope**  The unbound bispecific antibody has asymmetric heavy chains and a common light chain. Its variable domains use single ABodyBuilder2 models. Fc glycans are omitted.

**Evidence and limitations**  Chains L and M share an identical 214-residue sequence and H and K differ, consistent with a common-light-chain design. The catalytic alignment of FIXa and FX remains untested.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-28) · [Files](../Relaxed/28_Emicizumab) · [Research article](https://doi.org/10.1160/th17-01-0030)

## 29  Teclistamab · BCMA × CD3

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can accept the four antibody chains. The auxiliary Fab in 12ER provides no constraint on the CD3 arm, and AF3 cannot fix the gap between the BCMA-bearing cell and the T cell.

**Background**  Teclistamab recruits CD3-positive T cells to BCMA-positive cells in multiple myeloma.

**Challenge**  The auxiliary Fab in 12ER helped resolve the BCMA interface. The antibody’s CD3 arm and the spacing between two cell surfaces still need separate constraints.

**Model and scope**  The unbound bispecific IgG uses ABodyBuilder2 variable domains and a reconstructed antibody scaffold. Fc glycans are omitted.

**Evidence and limitations**  The model pairs H with L and K with M through two explicit heavy–light disulfides. This accounts for the two Fab arms, while simultaneous engagement of BCMA and CD3 remains open.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-29) · [Files](../Relaxed/29_Teclistamab) · [Research article](https://doi.org/10.1182/bloodadvances.2026020381)

## 30  Blinatumomab · CD19 × CD3

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can predict a pose for the 504-residue tandem scFv. The GGGGS junction permits several interdomain angles, and the input cannot prescribe the heights of both CD19 and CD3 above their respective membranes.

**Background**  Blinatumomab redirects T cells toward CD19-positive B-cell precursors in acute lymphoblastic leukemia.

**Challenge**  The short junction between the two binding modules permits several angles. The heights of CD19 and CD3 above their membranes would narrow this range.

**Model and scope**  Two scFvs are linked in a 504-residue construct including a terminal His tag. The scFv models come from ABodyBuilder2. Their relative angle is an assumption.

**Evidence and limitations**  The GGGGS junction is continuous, and the four variable domains each carry a disulfide. These checks support the tandem fold while leaving the cell-to-cell gap undetermined.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-30) · [Files](../Relaxed/30_Blinatumomab) · [Research article](https://doi.org/10.1200/jco.2014.56.3247)

## 31  Glofitamab · CD20 × CD3

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can accept all five chains of the 2+1 construct. Specifying two CD20 copies and one CD3 complex still leaves their membrane spacing and simultaneous occupancy of the three intended binding sites unconstrained.

**Background**  Glofitamab uses two binding sites for CD20 on B cells and one for CD3 on T cells in the treatment of B-cell lymphoma.

**Challenge**  Binding two CD20 molecules constrains the tandem arm. The remaining reach toward CD3 depends on how far apart those CD20 molecules sit.

**Model and scope**  The proposed 2+1 architecture combines two CD20 Fabs and a CD3 CrossFab. The exchanged region and tandem Fab orientation are modeled.

**Evidence and limitations**  The 674-residue K chain links to M at Cys222 and N at Cys447, consistent with two Fab modules on that chain. Triple occupancy remains a hypothesis.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-31) · [Files](../Relaxed/31_Glofitamab) · [Research article](https://doi.org/10.1200/jco.20.03175)

## 32  Zanidatamab · Biparatopic HER2

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model the three-chain antibody or include HER2 molecules. The partially resolved 8FFJ template cannot force the flexible arms into a chosen arrangement that bridges two neighboring receptors at a specified distance.

**Background**  Zanidatamab recognizes two distinct sites on HER2. Its ability to cluster receptors makes the relative positions of its binding domains important.

**Challenge**  The bound domains in 8FFJ leave flexible segments unresolved. Connecting them to Fc while preserving both interfaces constrains how neighboring receptors can be bridged.

**Model and scope**  The unbound model contains a Fab–Fc chain, its light chain and an scFv–Fc chain. A separate 8FFJ structure shows the resolved HER2-bound domains.

**Evidence and limitations**  The H–L disulfide supports the Fab arm and two H–K links join the Fc-bearing chains. The arrangement of the free arms alone gives no receptor cluster size.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-32) · [Files](../Relaxed/32_Zanidatamab) · [Research article](https://doi.org/10.1038/s41467-023-37029-3)

## 33  Etanercept · TNFR2–Fc

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model the TNFR2–Fc dimer. A local TNF–receptor template such as 3ALQ cannot fix the path of the flexible stalks or require both arms to engage the same TNF trimer.

**Background**  Etanercept captures TNF through soluble receptor domains and limits TNF-driven inflammation.

**Challenge**  The TNF–TNFR2 interface in 3ALQ leaves open whether both receptor arms on one Fc can reach the same TNF trimer. The flexible receptor stalk is critical.

**Model and scope**  The model links the TNFR2 ectodomain to Fc and interpolates the membrane-proximal segment. The 467-residue chains follow the ChEMBL sequence. Glycans are omitted.

**Evidence and limitations**  Identical chains linked by disulfides at positions 240, 246 and 249 support a dimeric scaffold. TNF binding stoichiometry requires solution measurements.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-33) · [Files](../Relaxed/33_Etanercept) · [Research article](https://doi.org/10.1038/s41598-017-04320-5)

## 34  Aflibercept · VEGF trap

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 accepts the engineered FLT1–KDR–Fc sequence. Templates 1FLT and 3V2A describe separate receptor fragments, so they cannot lock the angle at the fusion junction or require both arms to surround one VEGF dimer.

**Background**  Aflibercept sequesters VEGF through a hybrid receptor surface, limiting the signal for vascular growth and leakage.

**Challenge**  The receptor domains come from different proteins. Their separate experimental structures leave the angle across the engineered junction undetermined.

**Model and scope**  Each chain fuses FLT1 D2 and KDR D3 to Fc, using 1FLT and 3V2A as domain references. The relative domain orientations are modeled.

**Evidence and limitations**  The two identical 430-residue chains are continuous and joined at Cys211 and Cys214. This supports the dimeric scaffold, while the geometry around a bound VEGF dimer remains to be tested.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-34) · [Files](../Relaxed/34_Aflibercept) · [Research article](https://doi.org/10.1007/s11912-013-0368-7)

## 35  Luspatercept · ActRIIB–Fc

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can propose an unbound luspatercept dimer. The activin complex in 1S4Y does not specify how the engineered ActRIIB arms move relative to Fc or which two-arm arrangement predominates for a particular ligand.

**Background**  Luspatercept traps selected TGF-β family ligands and promotes late-stage red blood cell maturation in some anemias.

**Challenge**  The activin complex in 1S4Y provides a receptor reference. The engineered ActRIIB sequence and Fc tether alter the constraints on how a ligand can bind.

**Model and scope**  The free dimer contains two 335-residue chains carrying an ActRIIB variant and Fc. The model proposes one domain arrangement and omits glycans.

**Evidence and limitations**  Disulfides at Cys114 and Cys117 hold the two receptor–Fc chains together in one modeled arrangement. Ligand selectivity requires binding data.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-35) · [Files](../Relaxed/35_Luspatercept) · [Research article](https://doi.org/10.1111/jcmm.15243)

## 36  K48/K63-branched ubiquitin

Experimental reference · Covalent topology

**What limits a direct AF3 prediction?**  AF3 can accept three ubiquitin chains. With all three represented as polymers, its bondedAtomPairs field cannot require one Gly76 terminus to connect to Lys48 and the other to Lys63 on the same acceptor, as in 7NBB.

**Background**  A single ubiquitin can accept branches at Lys48 and Lys63, creating a recognition surface for proteins that bind or remove branched chains.

**Challenge**  The current AlphaFold 3 input format cannot require these two isopeptide bonds while retaining all three ubiquitins as separate polymers.

**Model and scope**  A recognition complex retains resolved chains and two explicit isopeptide links at Lys48 and Lys63.

**Evidence and limitations**  In 7NBB the Gly76 carbonyls of chains C and E connect to Lys48 and Lys63 on chain A at 1.327 and 1.321 Å. The two links establish the branch pattern in this bound state.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-36) · [Files](../Relaxed/36_Branched-Ub) · [Research article](https://doi.org/10.1038/s41594-024-01354-y)

## 37  Benenodin-1 · Two threaded states

Experimental reference · Covalent topology

**What limits a direct AF3 prediction?**  AF3 may generate a threaded peptide conformation. Even a custom chemical component encoding the Gly1–Asp8 ring leaves the threading position unspecified, so the input cannot directly select between the two NMR states of benenodin-1-dC5.

**Background**  Benenodin-1 is a lasso peptide whose tail can slide through its ring between two experimentally observed positions.

**Challenge**  Both states share the Gly1–Asp8 ring closure. Specifying that covalent bond leaves the position of the tail inside the ring ambiguous.

**Model and scope**  Two threaded states of benenodin-1-dC5 are available. Each PDB contains its first conformer. The original mmCIF files contain the NMR ensembles.

**Evidence and limitations**  In the first NMR models, the tail Cα nearest the centroid of the eight ring Cα atoms shifts from Gln15 in 5TJ1 to Ala16 in 6B5W. Each archive contains 20 conformers, so this comparison describes two snapshots.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-37) · [Files](../Relaxed/37_Benenodin) · [Research article](https://doi.org/10.1021/jacs.7b04830)

## 38  Bicyclic peptide · TfR1

Computational model · Covalent topology

**What limits a direct AF3 prediction?**  Local AF3 can describe the crosslinking scaffold and fluorescent arm through custom chemical components and ligand bonds. Encoding the three cysteine attachments still leaves the new dye’s orientation relative to TfR1 uncertain.

**Background**  Transferrin receptor 1 binds a bicyclic peptide used in studies of targeted oligonucleotide delivery. Here a fluorescent label illustrates a possible attachment site.

**Challenge**  The parent complex in 9GH7 constrains the peptide’s two loops. The added fluorescent arm can adopt many poses near the receptor surface.

**Model and scope**  The peptide retains a three-point crosslink. A hydrophilic spacer connects an illustrative fluorescein payload to the N terminus. The original complex is included.

**Evidence and limitations**  The three scaffold bonds to Cys2, Cys10 and Cys14 measure 1.811–1.818 Å, consistent with thioethers. The effect of the fluorescent arm on binding is unknown.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-38) · [Files](../Relaxed/38_TfR1-Bicycle) · [Research article](https://doi.org/10.1093/nar/gkaf270)

## 39  Secretory IgM core

Experimental reference · Large assemblies

**What limits a direct AF3 prediction?**  AF3 can model components of the secretory IgM core. The 7K0C coordinates leave the Fab array unresolved, and the input cannot specify a pattern of simultaneous Fab contacts across a mucosal antigen surface.

**Background**  Secretory IgM protects mucosal surfaces. Its pentameric core supports multiple antigen-binding arms and associates with a secretory component.

**Challenge**  The J chain and secretory component break the symmetry of the core. Flexible Fab arms add uncertainty to how many sites can reach an antigen array at once.

**Model and scope**  The core contains the J chain and secretory component. The full set of Fab arms is unresolved.

**Evidence and limitations**  The 7K0C coordinates show ten heavy-chain fragments arranged around a single J chain. Seven gaps remain in the protein coordinates, and the number of occupied antigen sites is undetermined.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-39) · [Files](../Relaxed/39_IgM) · [Research article](https://doi.org/10.1016/j.str.2021.01.002)

## 40  Six Fc dimers · C1q heads

Computational model · Large assemblies

**What limits a direct AF3 prediction?**  The six Fc dimers and six C1q heads contain at least 5,032 visible standard residues, exceeding the 5,000-token AlphaFold Server limit. Local AF3 can handle larger inputs given enough hardware. The six head placements still require external constraints.

**Background**  IgG molecules bound on a cell surface can form an Fc ring that recruits C1q to initiate classical complement activation.

**Challenge**  A local C1q–Fc interface leaves the relative angles of six heads uncertain. The collagen-like stalks and surface-bound IgG arms would constrain those angles.

**Model and scope**  Six Fc dimers each receive a trimeric gC1q head by alignment to 6FCZ. This layer omits collagen stalks, Fab arms and the membrane.

**Evidence and limitations**  All six modeled heads make local contacts with their assigned Fc dimers, with heavy atoms within 4 Å. Whether the complete C1 complex can adopt this arrangement remains open.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-40) · [Files](../Relaxed/40_Fc6-C1q) · [Research article](https://doi.org/10.1126/science.aao4988)

## 41  Ferritin · Partial receptor occupancy

Experimental reference · Large assemblies

**What limits a direct AF3 prediction?**  The ferritin cage and receptor in 6GSR contain at least 5,394 modeled standard residues, above the 5,000-token AlphaFold Server cap. AF3 can model smaller interfaces, while the complete assembly requires a specific pattern of partial occupancy.

**Background**  Human heavy-chain ferritin stores iron in a protein cage and can bind transferrin receptor 1 at the cell surface.

**Challenge**  The much larger receptor spans neighboring subunits of the 24-mer. Cage symmetry alone cannot specify receptor occupancy.

**Model and scope**  The reference structure contains a 24-subunit ferritin assembly with partial occupancy by transferrin receptor.

**Evidence and limitations**  In the B/Q receptor dimer of 6GSR, chain B comes within 4 Å of ferritin chains M and N, supporting an interface shared by adjacent subunits. Saturation remains undetermined.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-41) · [Files](../Relaxed/41_Ferritin) · [Research article](https://doi.org/10.1038/s41467-019-09098-w)

## 42  AAV2 · Capsid assembly

Experimental reference · Large assemblies

**What limits a direct AF3 prediction?**  The archived 1LP3 capsid assembly contains 60 copies of 519 resolved residues each. Its 31,140 modeled residues alone exceed the 5,000-token submission limit of AlphaFold Server. The archive lists 249,120 atoms.

**Background**  The experimental AAV2 capsid entry 1LP3 is an example of a large assembly in the Protein Data Bank.

**Challenge**  The atom count exceeds the five-digit serial field of the legacy PDB format. Viewing one file fragment hides most of the deposited structure.

**Model and scope**  The deposited biological assembly contains resolved regions of 60 capsid subunits. Its 249,120 atoms are available together in mmCIF or across three PDB parts.

**Evidence and limitations**  The complete view covers all 60 subunits listed in biological assembly 1. The display is limited to the capsid regions resolved in that entry.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-42) · [Files](../Relaxed/42_AAV2) · [Research article](https://doi.org/10.1073/pnas.162250899)

## 43  Nucleosome array · H2B ubiquitination

Computational model · Covalent topology

**What limits a direct AF3 prediction?**  AF3 accepts protein and DNA chains. When H2B and ubiquitin retain separate polymer identities, bondedAtomPairs cannot require the isopeptide bond between Lys117 of chain K and Gly76 of chain z in the tetranucleosome.

**Background**  Ubiquitin attached to histone H2B changes the surface that chromatin-binding proteins encounter. An array also brings neighboring nucleosomes into view.

**Challenge**  The single nucleosome in 6JMA gives a local reference. AlphaFold 3 cannot directly require the isopeptide bond with both proteins kept as polymer chains, and the array may restrict ubiquitin orientation.

**Model and scope**  Gly76 of ubiquitin connects to H2B Lys117 in chain K of a tetranucleosome. The model uses 6JMA as an alignment reference, with four reconstructed Ser128–Lys129 junctions.

**Evidence and limitations**  The distance from chain K Lys117 NZ to chain z Gly76 C is 1.348 Å after removal of the terminal OXT. This supports an amide junction, while the orientation of ubiquitin remains a modeling choice.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-43) · [Files](../Relaxed/43_Nucleosome) · [Research article](https://doi.org/10.1101/gad.323790.118)

## 44  Collagen fibril · Crosslink geometry

Mixed or simplified model · Covalent topology

**What limits a direct AF3 prediction?**  AF3 can model collagen fragments. The chosen lattice offset between neighboring triple helices and the illustrative path between Lys9 and Lys942 require external geometric constraints, while the 3HR2 trace leaves the crosslink chemistry unresolved.

**Background**  Crosslinks between neighboring collagen triple helices contribute to the mechanical properties of fibrils. The axial offset determines which sites can approach each other.

**Challenge**  The low-resolution 3HR2 trace leaves lysine side-chain orientations and crosslink chemistry unresolved. A backbone distance can test only an initial geometric condition.

**Model and scope**  A translated triple helix places the two selected Lys Cα sites roughly 12 Å apart. Chain X sketches a possible crosslink path, with chemistry unspecified.

**Evidence and limitations**  The modeled Cα separation between Lys9 on chain C and Lys942 on E is 12.02 Å. A sample-specific crosslink assignment and its permitted span would be needed to judge this pairing.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-44) · [Files](../Relaxed/44_Collagen) · [Research article](https://doi.org/10.1073/pnas.0502718103)

## 45  MZ1 · Extended E3 assembly

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can accept MZ1 and the ligase proteins. Its templates cannot rigidly preserve the 5T35 ternary interface while placing CUL2 and RBX1 exactly as in 5N4W. The missing E2–ubiquitin also leaves transfer geometry unresolved.

**Background**  The degrader MZ1 recruits BRD4 to the VHL ubiquitin ligase. Productive protein degradation also depends on how the target approaches the ubiquitin donor.

**Challenge**  5T35 resolves the recognition complex. The relative motion of the cullin scaffold and the position of a ubiquitin-loaded E2 introduce additional degrees of freedom.

**Model and scope**  Alignment on Elongin B/C and VHL adds CUL2 and RBX1 to the ternary complex. E2–ubiquitin is absent, so the transfer site remains uncertain.

**Evidence and limitations**  MZ1 lies within 4 Å of both BRD4 and VHL, and CUL2 contacts Elongin C and RBX1, supporting continuity of the extended assembly. Productive ubiquitin transfer requires additional evidence.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-45) · [Files](../Relaxed/45_MZ1) · [Research article](https://doi.org/10.1038/nchembio.2329)

## 46  Abraxane · Albumin-bound paclitaxel

Mixed or simplified model · Large assemblies

**What limits a direct AF3 prediction?**  AF3 can model albumin with paclitaxel as a ligand. Its molecular inputs cannot directly encode a 130 nm particle envelope or the distribution of amorphous drug within the formulation, which the cutaway illustrates with sampling points.

**Background**  Abraxane is a nanoparticle formulation that carries the anticancer drug paclitaxel with albumin. Its size describes a population of particles.

**Challenge**  Many arrangements of protein and amorphous drug can have the same diameter. The structures of isolated albumin and paclitaxel leave the internal distribution ambiguous.

**Model and scope**  An illustrative 130 nm particle uses points for albumin centers and drug-rich regions. Separate structures describe albumin and paclitaxel. Point counts encode display density.

**Evidence and limitations**  The points span about 129.9 nm along each axis, as expected from the size restraint. The locations of drug-rich regions remain illustrative.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-46) · [Files](../Relaxed/46_Abraxane) · [Research article](https://doi.org/10.1371/journal.pone.0131429)

## 47  Ciliary doublet microtubule

Experimental reference · Large assemblies

**What limits a direct AF3 prediction?**  The 6U42 doublet repeat contains at least 172,054 modeled standard amino acid residues, far beyond the 5,000-token AlphaFold Server limit. AF3 can address smaller subcomplexes, while the archived repeat also specifies distinct positions for hundreds of chains.

**Background**  Ciliary doublet microtubules form a scaffold for movement. Proteins bound along the tubulin lattice follow several different repeat patterns.

**Challenge**  Copying a single tubulin unit would erase the distinct positions of accessory proteins. Legacy PDB fields also limit chain identifiers in a large repeat.

**Model and scope**  The resolved repeat contains 1,358,547 atoms. The full assembly underwent local geometric refinement and is also divided into 16 PDB parts.

**Evidence and limitations**  The partition map preserves 961 distinct source chain identifiers, including nonpolymer entries, and the atom totals match the complete 6U42 repeat. The local edits still require validation against the density map.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-47) · [Files](../Relaxed/47_Microtubule) · [Research article](https://doi.org/10.1016/j.cell.2019.09.030)

## 48  Ex3 · EGFR × CD3

Experimental reference · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model Ex3 with EGFR and CD3 for either domain order. Sampling several predictions does not guarantee one structure for each deposited state, so a matched comparison of all six antigen separations requires the experimental coordinates.

**Background**  Ex3 links EGFR and CD3. Its two variable-domain orders provide an experimental comparison of how domain order changes antigen spacing.

**Challenge**  A single structure misses the differences between conformational states. Different amounts of resolved antigen can also shift a calculated centroid.

**Model and scope**  Six ternary complexes cover the HL and LH domain orders in closed, middle and open states. The deposited models use simplified side chains, including polyalanine regions.

**Evidence and limitations**  Using 508 shared EGFR and 168 shared CD3 Cα sites, LH exceeds HL in antigen centroid distance by 14.96, 13.15 and 8.50 Å in the closed, middle and open pairs. Membrane spacing remains unknown.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-48) · [Files](../Relaxed/48_Ex3) · [Research article](https://doi.org/10.1016/j.celrep.2025.115965)

## 49  Tarlatamab · DLL3 × CD3

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can process tarlatamab’s 982-residue chain. The input cannot lock the single-chain Fc orientation relative to both scFvs while enforcing the membrane clearance needed for the DLL3 and CD3 binding sites to engage simultaneously.

**Background**  Tarlatamab recruits T cells to DLL3-expressing small-cell lung cancer cells. A single-chain Fc module extends its time in circulation.

**Challenge**  The Fc module takes up space near the two binding modules. Its orientation relative to the two cell surfaces depends on the linkers and the DLL3 and CD3 epitopes.

**Model and scope**  A 982-residue fusion combines tandem scFvs with single-chain Fc. The scFv structures come from ABodyBuilder2. Relative domain orientations are modeled.

**Evidence and limitations**  Disulfides join Cys506 to Cys761 and Cys509 to Cys764 within the same chain, bringing the two Fc segments together. Whether this pose leaves room for both cell surfaces is untested.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-49) · [Files](../Relaxed/49_Tarlatamab) · [Research article](https://doi.org/10.1200/jco.22.02823)

## 50  Tebentafusp · TCR–anti-CD3 fusion

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 accepts TCR chains, peptide and HLA. The unrelated 6VM7 template supplies a fold, while the gp100-specific docking pose and the orientation of the linked anti-CD3 module across a second membrane require independent constraints.

**Background**  Tebentafusp recruits T cells through CD3 while recognizing a gp100 peptide presented by HLA-A*02:01 on melanoma cells.

**Challenge**  The peptide and its presenting HLA jointly define the TCR binding surface. A TCR fold borrowed from another complex leaves peptide-specific contacts and the approach to CD3 uncertain.

**Model and scope**  A TCR α chain pairs with an anti-CD3 scFv–TCR β fusion. 6VM7 supplies the TCR fold only. The interdomain angle is hypothetical.

**Evidence and limitations**  A 2.033 Å disulfide between Cys157 and Cys427 supports pairing of the 195-residue α chain and the 500-residue fusion chain. The gp100–HLA docking pose remains unresolved here.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-50) · [Files](../Relaxed/50_Tebentafusp) · [Research article](https://doi.org/10.1158/1078-0432.ccr-20-1247)

## 51  Amivantamab · EGFR × MET

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can propose a free amivantamab conformation. The MET interface in 6WVZ leaves EGFR placement open, and the native input cannot fix both receptor anchors at a chosen distance on one membrane while requiring dual engagement.

**Background**  Amivantamab targets the receptor tyrosine kinases EGFR and MET, two signaling pathways implicated in lung cancer.

**Challenge**  The MET–Fab complex in 6WVZ constrains one arm. Simultaneous binding on a cell depends on the height and tilt of both receptors and their separation along the membrane.

**Model and scope**  The unbound bispecific model contains two reconstructed arms with ABodyBuilder2 variable domains. Fc glycans are omitted.

**Evidence and limitations**  Each heavy chain has a disulfide to its partner light chain. The N-terminal heavy-chain Cα atoms are 134.1 Å apart in this pose, a measure of arm spread that varies with the hinge.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-51) · [Files](../Relaxed/51_Amivantamab) · [Research article](https://doi.org/10.1016/j.jbc.2021.100641)

## 52  Faricimab · VEGF-A × Ang-2

Computational model · Conformational ensembles

**What limits a direct AF3 prediction?**  AF3 can accept the four CrossMAb chains with their exchanged domains. Predicting one pose cannot determine how often VEGF-A and angiopoietin-2 occupy both arms together or how ligand oligomerization changes the hinge ensemble.

**Background**  Faricimab inhibits VEGF-A and angiopoietin-2 in retinal vascular disease. Each arm recognizes a different soluble ligand.

**Challenge**  The exchanged antibody domains complicate chain assignment. The oligomeric states of both ligands also affect the space available to the hinge.

**Model and scope**  The unbound CrossMAb uses related immunoglobulin folds to approximate the exchanged region. Each variable domain has one modeled conformation.

**Evidence and limitations**  The disulfide linking residue 360 on H to 365 on K and the two heavy–light links support chain pairing. The swapped region and dual-ligand poses need independent structural evidence.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-52) · [Files](../Relaxed/52_Faricimab) · [Research article](https://doi.org/10.1016/j.ophtha.2019.03.023)

## 53  Ozoralizumab · TNF and albumin

Experimental reference · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model the TNF-binding and albumin-binding domains. Separate templates 8Z8M and 8Z8V cannot force both outer domains onto the same TNF trimer while retaining the albumin orientation observed in the 21TV complex.

**Background**  Ozoralizumab places an albumin-binding domain between two TNF-binding domains, combining TNF neutralization with prolonged circulation.

**Challenge**  The separate interfaces in 8Z8M and 8Z8V leave the angle of albumin relative to the TNF trimer uncertain. The two flexible linkers can permit several relative poses.

**Model and scope**  The experimental complex contains ozoralizumab, a TNF trimer and albumin.

**Evidence and limitations**  Cryo-EM entry 21TV shows both end domains bound to one TNF trimer while the central domain binds albumin. Chain A has coordinate gaps after residues 113 and 239, leaving both linker paths incomplete.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-53) · [Files](../Relaxed/53_Ozoralizumab) · [Research article](https://doi.org/10.1016/j.bbrc.2026.153572)

## 54  Caplacizumab · Tandem VHHs

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model the tandem VHH chain. The single A1–VHH interface in 7EOW leaves the relative angle between neighboring A1 domains unspecified, so it cannot establish which sites the three-alanine linker allows both modules to reach together.

**Background**  Caplacizumab blocks platelet binding to the A1 domain of von Willebrand factor in acquired thrombotic thrombocytopenic purpura.

**Challenge**  7EOW captures a single binding module with one A1 domain. Simultaneous binding by both modules depends on how adjacent A1 domains sit in the multimer.

**Model and scope**  Two VHHs share an Ala–Ala–Ala linker in a 259-residue chain. The model proposes one relative angle.

**Evidence and limitations**  Both 128-residue modules have identical sequences, with four continuous peptide bonds of 1.339–1.344 Å across the three-alanine linker. The distance between occupied A1 sites remains unknown.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-54) · [Files](../Relaxed/54_Caplacizumab) · [Research article](https://doi.org/10.1016/j.bbrc.2021.06.030)

## 55  Rilonacept · IL-1 trap

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model both IL-1 receptor domains and Fc. Its input offers no direct constraint to hold the tandem domains in the selected open arrangement or specify whether one chain or two should capture IL-1.

**Background**  Rilonacept traps IL-1 using binding domains from the signaling receptor and its accessory protein.

**Challenge**  In 4DEP these domains approach the cytokine on separate chains. Joining them in tandem changes which orientations the linker can reach.

**Model and scope**  Each 880-residue chain carries IL1RAcP and IL1R1 ectodomains in tandem. The model uses an open arrangement and omits glycans.

**Evidence and limitations**  Interchain disulfides at Cys659 and Cys662 span 2.032 and 2.030 Å, supporting the modeled dimer. Whether both domains can clasp one IL-1 molecule remains open.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-55) · [Files](../Relaxed/55_Rilonacept) · [Research article](https://doi.org/10.1038/nsmb.2260)

## 56  Abatacept · CTLA-4–Fc

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model CTLA-4–Fc and its CD80 or CD86 partners. A prediction of soluble domains leaves the membrane anchor positions unspecified, so it cannot directly test two-arm engagement at a chosen cell-surface spacing.

**Background**  Abatacept binds CD80 and CD86 to reduce the costimulatory signal that activates T cells.

**Challenge**  A CTLA-4 binding interface gives a local orientation. Simultaneous engagement by two arms also depends on the hinge and ligand spacing on the cell surface.

**Model and scope**  The dimer uses the mature CTLA-4–Fc sequence after removal of 25 precursor residues. The model omits glycans and proposes one domain arrangement.

**Evidence and limitations**  The model draws on the CTLA-4–CD80 interface in 1I8L and the Fc structure in 1E4K. A 2.032 Å Cys121 bridge joins the two chains, leaving the spacing of membrane-bound partners unresolved.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-56) · [Files](../Relaxed/56_Abatacept) · [Research article](https://doi.org/10.1038/35069118)

## 57  Asfotase alfa · Enzyme–Fc fusion

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can accept the TNAP–Fc sequence with its ten terminal aspartates. The input lacks a mineral surface and an adsorption constraint to orient both tails, leaving the enzyme’s active-site exposure at the bone interface unresolved.

**Background**  Asfotase alfa replaces deficient alkaline phosphatase in hypophosphatasia. An acidic peptide helps direct the enzyme to bone mineral.

**Challenge**  The enzyme structure alone leaves the flexible tail’s adsorption geometry and the exposure of the active site at the mineral surface undetermined.

**Model and scope**  Two 726-residue TNAP–Fc chains end in acidic D10 tails. Their relative orientation is illustrative. Glycans are omitted.

**Evidence and limitations**  The catalytic domain follows 7YIV and residues 717–726 form the expected ten-Asp tail. The mineral surface is absent, so the pose cannot establish adsorption strength.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-57) · [Files](../Relaxed/57_Asfotase) · [Research article](https://doi.org/10.1358/dot.2016.52.5.2482878)

## 58  Vutrisiran · GalNAc–siRNA

Computational model · Covalent topology

**What limits a direct AF3 prediction?**  AlphaFold Server accepts RNA duplexes and selected 2′-O-methyl residues. Its lists omit the 2′-fluoro substitutions and the L96 ligand, so the exact vutrisiran conjugate needs additional chemical definitions and an explicit terminal attachment in local AF3.

**Background**  Vutrisiran uses GalNAc recognition by hepatocytes to deliver an siRNA that lowers transthyretin production.

**Challenge**  A sugar-binding site constrains one branch. Simultaneous binding by three branches would require the spacing and orientations of multiple receptor domains.

**Model and scope**  A 21/23-nt duplex carries triantennary GalNAc at the sense-strand 3′ end. A second structure aligns one branch to the ASGPR sugar site in 9G76.

**Evidence and limitations**  The terminal O3′ on sense residue 21 lies 1.596 Å from P2 of the L96 cluster. This supports the attachment geometry, while the 9G76 alignment tests only one sugar contact.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-58) · [Files](../Relaxed/58_Vutrisiran) · [Research article](https://doi.org/10.1080/13506129.2022.2091985)

## 59  Nedosiran · Four GalNAc units

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AlphaFold Server can accept the two RNA sequences, but its RNA modification list lacks the four sugar-bearing nucleosides at sense positions 27–30. Its protein glycosylation option cannot place these branches on an RNA hairpin.

**Background**  Nedosiran targets hepatic LDHA to reduce oxalate production in primary hyperoxaluria type 1.

**Challenge**  Four sugar-bearing nucleosides sit in a flexible loop. A two-strand sequence alone leaves the loop geometry and distances between the sugars open.

**Model and scope**  The 36/22-nt construct follows the label, with four GalNAc nucleosides. The hairpin and linkers are approximate. The model includes a 5′ methyl phosphate end group.

**Evidence and limitations**  The file contains 57 phosphorus and six sulfur atoms, matching the label counts. Four links at sense positions 27–30 establish placement along the strand, while receptor occupancy remains unknown.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-59) · [Files](../Relaxed/59_Nedosiran) · [Research article](https://doi.org/10.1007/s40265-023-01976-4)

## 60  Givosiran · L96–siRNA

Computational model · Covalent topology

**What limits a direct AF3 prediction?**  AlphaFold Server supports some methylated RNA nucleosides but cannot directly encode givosiran’s full pattern of 16 fluorines, six phosphorothioates and a terminal L96 cluster. Local AF3 can use custom components once their chemistry and attachment atoms are defined.

**Background**  Givosiran suppresses hepatic ALAS1 to reduce heme precursor accumulation in acute hepatic porphyria.

**Challenge**  The sequence uses shorthand for 2′-fluoro and 2′-O-methyl sugars. The L96 symbol also represents a branched chemical group with its own attachment atom.

**Model and scope**  The 21/23-nt duplex includes triantennary GalNAc. A separate ASGPR model aligns one sugar branch to 9G76. Multivalent binding remains untested.

**Evidence and limitations**  The free duplex contains 16 fluorines and six sulfurs, consistent with its modification map. The S21 O3′–L96 P2 distance is 1.596 Å, supporting the local junction but leaving the branch ensemble unresolved.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-60) · [Files](../Relaxed/60_Givosiran) · [Research article](https://doi.org/10.2147/dddt.s281631)

## 61  Patisiran · siRNA duplex

Computational model · Large assemblies

**What limits a direct AF3 prediction?**  AlphaFold Server accepts duplex RNA and the OMC and OMU modifications used here. Its RNA list lacks deoxythymidine for the dTdT overhangs, and the duplex input leaves the distribution of RNA within lipid nanoparticles unspecified.

**Background**  Patisiran delivers TTR-directed siRNA to the liver in a lipid nanoparticle.

**Challenge**  Particle size and lipid fractions permit many internal RNA arrangements. Predicting one duplex leaves the packaging problem open.

**Model and scope**  The 21/21-nt duplex carries dTdT overhangs. The lipid nanoparticle is outside this model.

**Evidence and limitations**  Each strand ends in two deoxythymidines. Together the two 21-mers contain the expected 40 backbone phosphorus atoms, supporting the free cargo model. RNA–lipid contacts remain unknown.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-61) · [Files](../Relaxed/61_Patisiran) · [Research article](https://doi.org/10.1016/j.dmpk.2021.100424)

## 62  Ago2 · Guide and target RNA

Experimental reference · Conformational ensembles

**What limits a direct AF3 prediction?**  AF3 can model Ago2, guide RNA and target RNA together. The specific 4W5O pairing register at guide positions 2–9 and the experimental pattern of unresolved residues are observations that a sequence input cannot directly prescribe.

**Background**  Human Argonaute 2 uses a bound guide RNA to recognize complementary sites in a target transcript.

**Challenge**  After loading, the guide strand engages the target. Different experimental structures can capture different sequences and pairing states.

**Model and scope**  The human Ago2 reference retains the deposited guide sequence and the resolved portion of the target RNA.

**Evidence and limitations**  4W5O preserves 20 resolved guide nucleotides on B and ten target nucleotides on D. Their contacts provide a reference for local pairing, with limited coverage of the target transcript.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-62) · [Files](../Relaxed/62_Ago2) · [Research article](https://doi.org/10.1126/science.1258040)

## 63  Nusinersen · Phosphorothioate ASO

Computational model · Composition

**What limits a direct AF3 prediction?**  AlphaFold Server’s RNA menu lacks the 2′-MOE and phosphorothioate chemistry used throughout nusinersen. Local AF3 can represent specified modified components, but a single choice of 17 phosphorus configurations supplies no information about stereoisomer frequencies in a batch.

**Background**  Nusinersen binds SMN2 pre-mRNA to promote exon 7 inclusion in spinal muscular atrophy.

**Challenge**  Each phosphorothioate introduces a phosphorus stereocenter. A sequence with 17 unspecified centers permits up to 131,072 stereochemical assignments.

**Model and scope**  All 18 nucleotides use 2′-MOE chemistry. The chain has 17 phosphorothioate linkages and methylated pyrimidines. One illustrative phosphorus configuration is used at each site.

**Evidence and limitations**  The file contains 17 phosphorus and 17 sulfur atoms for 17 internucleotide links. That count supports full substitution, while the abundance of each stereoisomer requires measurements on the sample.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-63) · [Files](../Relaxed/63_Nusinersen) · [Research article](https://doi.org/10.3389/fncel.2022.942976)

## 64  Eteplirsen · PMO backbone

Computational model · Covalent topology

**What limits a direct AF3 prediction?**  AlphaFold Server can model the target RNA, but its nucleotide lists omit morpholino units and neutral phosphorodiamidate links. Local AF3 could treat a defined oligomer as a custom ligand, which changes how individual backbone positions are addressed.

**Background**  Eteplirsen promotes skipping of exon 51 in dystrophin pre-mRNA for patients with eligible Duchenne muscular dystrophy mutations.

**Challenge**  A standard RNA input would assign ribose and a charged phosphate backbone. The drug requires morpholine rings and neutral phosphorodiamidate linkages.

**Model and scope**  The 30 morpholino units include a 5′ cap. Geometry refinement followed a finite MMFF run that did not converge. The model samples phosphorus configurations in a single strand.

**Evidence and limitations**  Topology-guided refinement removed all 34 flagged nonbonded contacts below 2.2 Å. That improves the single-strand geometry, while the hybrid structure with the target RNA remains untested.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-64) · [Files](../Relaxed/64_Eteplirsen) · [Research article](https://doi.org/10.2147/dddt.s97635)

## 65  Eplontersen · GalNAc–ASO

Computational model · Conformational ensembles

**What limits a direct AF3 prediction?**  AlphaFold Server supports DNA and RNA chains, but neither modification list captures the 5–10–5 MOE gapmer with 13 phosphorothioates and a 5′ GalNAc cluster. Local AF3 requires explicit chemistry for those junctions.

**Background**  Eplontersen targets TTR RNA with an antisense strand. Its central DNA segment supports RNase H cleavage of the paired RNA.

**Challenge**  The single strand can change shape on hybridization. Comparing GalNAc accessibility with vutrisiran also requires accounting for the different linker and attachment end.

**Model and scope**  The 20-nt 5–10–5 MOE gapmer has 13 phosphorothioate linkages and a 5′ triantennary GalNAc cluster. Phosphorus configurations are illustrative.

**Evidence and limitations**  The first nucleotide’s O5′ lies 1.595 Å from P2 on the ligand, consistent with the intended 5′ junction. This free-strand pose gives no measure of sugar exposure after hybridization.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-65) · [Files](../Relaxed/65_Eplontersen) · [Research article](https://doi.org/10.1001/jama.2023.18688)

## 66  Avacincaptad pegol · PEG aptamer

Mixed or simplified model · Conformational ensembles

**What limits a direct AF3 prediction?**  AF3 can model RNA and complement C5. The 910 PEG beads here represent two flexible polymer arms, and AF3 has no input for this coarse representation or for the probability distribution of PEG shielding around the aptamer.

**Background**  Avacincaptad pegol is a C5-binding RNA aptamer used for geographic atrophy secondary to age-related macular degeneration.

**Challenge**  The folded RNA interface and the conformations of the flexible PEG arms require distinct constraints. The PEG mass alone gives little information about shielding of the C5 interface.

**Model and scope**  The extended strand uses simplified 2′-F and 2′-OMe rules and approximate terminal dT orientation. Two PEG arms use beads. The C5-bound fold remains open.

**Evidence and limitations**  The two arms contain 455 beads each. The geometry screen covers the 841 RNA heavy atoms only, so the rendering illustrates polymer reach while leaving PEG linkage chemistry and C5 contacts open.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-66) · [Files](../Relaxed/66_Avacincaptad) · [Research article](https://doi.org/10.1016/j.ophtha.2020.08.027)

## 67  Circular RNA · Closed trace

Mixed or simplified model · Covalent topology

**What limits a direct AF3 prediction?**  AF3 can accept a linear RNA sequence, but its manual bond field cannot require closure between two residues of the same RNA polymer. The 14 missing positions in 7SLQ also leave the interpolated path underdetermined.

**Background**  A minimal circular 7SK RNA construct in 7SLQ provides a reference for studying how RNA chain closure is represented.

**Challenge**  Only 51 of 65 nucleotides are visible on chain R. The missing segment at positions 8–21 leaves multiple possible paths for the backbone.

**Model and scope**  A 65-point C4′ trace illustrates closure by rearranging the ends and interpolating a gap in 7SLQ. End chemistry is unspecified. The original RNP is provided separately.

**Evidence and limitations**  The largest deviation from the prescribed trace step is 0.001 Å after refinement. This supports a continuous coarse path, with the terminal phosphodiester geometry still unspecified.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-67) · [Files](../Relaxed/67_circRNA) · [Research article](https://doi.org/10.1016/j.molcel.2022.03.001)

## 68  Cyclosporin A · Macrocycle

Experimental reference · Covalent topology

**What limits a direct AF3 prediction?**  AF3 can model cyclophilin and calcineurin. Preserving cyclosporin as an eleven-residue polymer prevents direct specification of the D-Ala1–Ala11 closure through bondedAtomPairs. Defining the whole ring as a ligand changes how those residues are indexed.

**Background**  Cyclosporin A binds cyclophilin. The resulting complex inhibits calcineurin, a phosphatase involved in T-cell activation.

**Challenge**  Keeping all 11 residue identities requires a head-to-tail bond within the peptide. AlphaFold 3 currently restricts manual specification of that bond in a polymer input.

**Model and scope**  The reference contains cyclosporin A, cyclophilin and calcineurin.

**Evidence and limitations**  In 1MF8 chain D, the D-Ala1 nitrogen and Ala11 carbonyl carbon are explicitly linked at 1.330 Å. This verifies ring closure in the bound state. Free-ring conformations may differ.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-68) · [Files](../Relaxed/68_Cyclosporin) · [Research article](https://doi.org/10.1073/pnas.212504399)

## 69  Etelcalcetide · CaSR disulfide

Experimental reference · Covalent topology

**What limits a direct AF3 prediction?**  AF3 can model CaSR and a suitably defined peptide, but bondedAtomPairs cannot require the Cys482–D-Cys2 disulfide while both partners remain polymers. The free drug also has a different disulfide partner from the receptor-bound form.

**Background**  Etelcalcetide activates the calcium-sensing receptor (CaSR) to reduce parathyroid hormone secretion in patients on hemodialysis.

**Challenge**  The free drug carries an L-cysteine partner. In the receptor complex the disulfide partner changes, and requiring this cross-chain link is difficult when both chains retain polymer identity.

**Model and scope**  The receptor-bound reference retains the deposited covalent connectivity.

**Evidence and limitations**  In both copies of 7M3G, CaSR Cys482 connects to peptide D-Cys2. The S–S distances of 2.037 and 2.033 Å support the bound topology. The exchange kinetics require separate measurements.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-69) · [Files](../Relaxed/69_Etelcalcetide) · [Research article](https://doi.org/10.1038/s41586-021-03691-0)

## 70  Linaclotide · Three disulfides

Computational model · Covalent topology

**What limits a direct AF3 prediction?**  AF3 may infer the three correct disulfides from linaclotide’s sequence. Its polymer input cannot require all three chosen pairings in advance. Encoding the entire molecule as a custom ligand preserves the bond graph while changing residue addressing.

**Background**  Linaclotide is a 14-residue guanylate cyclase C agonist. Three disulfides constrain its shape.

**Challenge**  Six cysteines allow 15 complete pairing patterns. The drug requires pairs 1–6, 2–10 and 5–13, which the current AlphaFold 3 polymer input cannot explicitly impose.

**Model and scope**  The chemical graph specifies all three disulfide pairs. The PDB is one RDKit conformer. See the SDF for bond orders and stereochemistry.

**Evidence and limitations**  The single-component model has three S–S distances of 2.052–2.063 Å, consistent with disulfide geometry. The SDF carries the pairing information, which distances alone cannot establish.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-70) · [Files](../Relaxed/70_Linaclotide) · [Research article](https://doi.org/10.1016/j.jpba.2024.116533)

## 71  Lanreotide · Peptide nanotube

Experimental reference · Large assemblies

**What limits a direct AF3 prediction?**  AlphaFold Server can fit smaller assemblies of standard peptides. The 800 octapeptides alone require at least 6,400 residue tokens, above its 5,000-token job limit. Modified residues add cost, and local AF3 capacity depends on hardware.

**Background**  Lanreotide is a cyclic somatostatin analogue that can self-assemble into hollow peptide nanotubes.

**Challenge**  A single peptide pose leaves the tube’s helical repeat undetermined. The cryo-EM asymmetric unit contains eight peptide environments to account for.

**Model and scope**  Biological assembly 1 contains 800 peptide chains with 800 recorded disulfides. The full mmCIF corresponds to 13 PDB parts.

**Evidence and limitations**  Each of the eight 7Q5A peptide copies recurs 100 times in the assembly. All 800 intrachain S–S distances fall between 2.033 and 2.041 Å. Tube lengths in a formulation can vary.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-71) · [Files](../Relaxed/71_Lanreotide) · [Research article](https://doi.org/10.1073/pnas.2120346119)

## 72  Glatiramer acetate · Peptide mixture

Computational model · Composition

**What limits a direct AF3 prediction?**  AF3 can predict any one of the five specified chains. Its sequence input requires a defined residue order and length, so the formulation’s average amino acid fractions cannot directly generate the batch’s sequence and size distributions.

**Background**  Glatiramer acetate is a mixture of four-amino-acid copolymers used to treat relapsing forms of multiple sclerosis.

**Challenge**  Average amino acid fractions leave both residue order and chain length undetermined. Every sequence submitted to a structure predictor fixes one such choice.

**Model and scope**  Five sample chains of 45–65 residues use the normalized Glu/Ala/Tyr/Lys molar proportions. Their sequences and conformations are simulated examples.

**Evidence and limitations**  The five samples contain 117 Ala in 275 residues, or 42.5%, close to the target 42.7%. Individual chains contain zero to ten Tyr, illustrating how little the mean predicts about one chain.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-72) · [Files](../Relaxed/72_Glatiramer) · [Research article](https://doi.org/10.1038/s41598-017-12416-1)

## 73  Enoxaparin · Low-molecular-weight heparin

Computational model · Composition

**What limits a direct AF3 prediction?**  Local AF3 can represent a specified oligosaccharide using linked chemical components. Enoxaparin’s molecular weight distribution leaves the sulfate positions and terminal sugars unspecified, so a single twelve-sugar graph cannot recover the preparation’s range of structures.

**Background**  Enoxaparin is a low-molecular-weight heparin anticoagulant. Its chains vary in length, sulfation and end groups.

**Challenge**  A molecular weight distribution leaves the positions of sulfate groups ambiguous. Those positions affect charge patterns and potential protein contacts.

**Model and scope**  A 12-sugar fragment based on 1HPN includes a terminal residue from 1BFC and an approximate reducing end. The model represents one member of a heterogeneous preparation.

**Evidence and limitations**  The 12-sugar example has 18 sulfur atoms and the unsaturated terminal sugar UAP from 1BFC. It illustrates a highly sulfated chain. The neutral acid representation limits electrostatic interpretation.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-73) · [Files](../Relaxed/73_Enoxaparin) · [Research article](https://doi.org/10.1080/14789450.2018.1480110)

## 74  Cisplatin · DNA crosslink

Experimental reference · Covalent topology

**What limits a direct AF3 prediction?**  AlphaFold Server accepts DNA, but its published ion list omits platinum and its ligand list omits CPT. Local AF3 can describe a platinum component, while bondedAtomPairs lacks the metal coordination type recorded for both guanine N7 contacts in 3LPV.

**Background**  Cisplatin can crosslink adjacent guanines on one DNA strand, altering local duplex geometry.

**Challenge**  Specifying a platinum ion alone leaves its coordination partners open. The deposited metal coordination records also carry information beyond a simple atom-pair list.

**Model and scope**  The complex shows a platinum–DNA crosslink. Use the deposited mmCIF for metal coordination and atom names.

**Evidence and limitations**  In 3LPV chain A, Pt binds the N7 atoms of DG6 and DG7 at 2.073 and 2.108 Å. Their N7–Pt–N7 angle of 90.9° is consistent with adjacent sites in square-planar Pt(II) coordination.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-74) · [Files](../Relaxed/74_Cisplatin) · [Research article](https://doi.org/10.1016/j.jinorgbio.2010.04.005)

## 75  Sotorasib · Covalent ligand

Experimental reference · Covalent topology

**What limits a direct AF3 prediction?**  AlphaFold Server can model KRAS with GDP but lacks MOV in its ligand list. Local AF3 supports the covalent adduct if the reacted ligand is defined and Cys12 SG is explicitly paired with MOV C25.

**Background**  Sotorasib binds the switch-II pocket of KRAS G12C and forms a covalent adduct at the mutant cysteine.

**Challenge**  AlphaFold 3 supports a named protein–ligand bond. The challenge here is to specify the reacted chemical component and identify the correct carbon atom.

**Model and scope**  This reference contains sotorasib covalently bound to KRAS G12C.

**Evidence and limitations**  The 6OIM record connects Cys12 SG to MOV C25 at 1.805 Å, consistent with a C–S bond. This experimental reference tests atom naming and adduct geometry. Reaction rates need independent data.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-75) · [Files](../Relaxed/75_Sotorasib) · [Research article](https://doi.org/10.1038/s41586-019-1694-1)

## 76  Lenalidomide · Molecular glue

Experimental reference · Spatial constraints

**What limits a direct AF3 prediction?**  AlphaFold Server accepts the individual protein sequences in 5FQD, but its ligand list omits lenalidomide (LVY). Local AF3 can include the ligand. Recovering its simultaneous contacts with CRBN and CK1α still requires comparison with the experimental interface.

**Background**  Lenalidomide acts as a molecular glue that recruits casein kinase 1α (CK1α) to cereblon (CRBN) for degradation.

**Challenge**  A ligand pose inside CRBN accounts for one side of the interface. The recruitment question also requires a compatible CK1α surface at the exposed face of the ligand.

**Model and scope**  The complex shows CRBN recruitment of CK1α by lenalidomide. Eight terminal bonds of Met or Ile were locally corrected.

**Evidence and limitations**  In each of the two 5FQD copies, ten CRBN and six CK1α residues have a heavy atom within 4 Å of lenalidomide. This supports contact with both proteins. Degradation efficiency remains a functional question.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-76) · [Files](../Relaxed/76_Lenalidomide) · [Research article](https://doi.org/10.1038/nature16979)

## 77  Doxil · Liposomal formulation

Mixed or simplified model · Large assemblies

**What limits a direct AF3 prediction?**  Local AF3 can accept doxorubicin as a ligand. The formulation also requires a lipid bilayer, a PEG brush and an internal drug phase. The input has no direct way to specify the 80 nm vesicle’s concentric surfaces and drug distribution.

**Background**  Doxil encapsulates doxorubicin in a PEG-coated liposome. The carrier and the internal drug phase occupy different length scales.

**Challenge**  The drug’s molecular graph leaves the bilayer thickness, PEG coverage and shape of the internal drug phase undetermined.

**Model and scope**  An 80 nm example shows the bilayer surfaces, PEG brush and intraliposomal drug phase. An individual doxorubicin molecule is also available. Point counts encode display density.

**Evidence and limitations**  The two membrane surfaces have radii of about 40 and 36 nm, leaving a 4 nm shell. The internal rod resembles features in cryo-TEM of Doxil-like liposomes. The sample points give no drug loading measurement.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-77) · [Files](../Relaxed/77_Doxil) · [Research article](https://doi.org/10.3390/pharmaceutics13010123)

## 78  Ferumoxytol · Core and shell

Mixed or simplified model · Large assemblies

**What limits a direct AF3 prediction?**  AlphaFold Server accepts iron ions, but individual ions do not specify a nonstoichiometric iron oxide lattice. The hydrated carbohydrate shell and colloidal size distribution require additional materials data beyond a molecular structure prediction.

**Background**  Ferumoxytol delivers iron intravenously using a carbohydrate-coated iron oxide nanoparticle.

**Challenge**  An ion list leaves the crystal lattice, nonstoichiometric composition and hydration of the flexible shell unspecified. These properties affect particle size.

**Model and scope**  An illustrative 23 nm particle contains a roughly 7 nm iron oxide core and a sampled carbohydrate shell. Point counts encode display density.

**Evidence and limitations**  The selected 23 nm outer diameter lies within the reported 17–31 nm colloidal range. This checks the illustrative scale. Iron content and crystal phase require materials characterization.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-78) · [Files](../Relaxed/78_Ferumoxytol) · [Research article](https://doi.org/10.7150/thno.67375)

## 79  Cilta-cel · CAR-T receptor

Computational model · Spatial constraints

**What limits a direct AF3 prediction?**  AF3 can model the receptor domains and BCMA. Its molecular input cannot directly impose receptor density, membrane tilt or antigen spacing across a cell surface, all of which influence engagement by the two recognition domains.

**Background**  Cilta-cel is a CAR T-cell therapy for multiple myeloma. Its receptor uses tandem single-domain antibodies to recognize BCMA.

**Challenge**  A receptor sequence leaves membrane tilt, receptor clustering and antigen spacing undetermined. These variables affect whether both domains can engage at once.

**Model and scope**  A mature LCAR-B38M construct uses a proxy VHH fold from 7EOW and an idealized transmembrane helix. The hinge and intracellular tail are modeled. The membrane, BCMA and cell are omitted.

**Evidence and limitations**  Two modeled disulfides, Cys22–96 and Cys146–217, span 2.035 and 2.036 Å. Their geometry supports the two antibody domains locally. The proxy template provides no BCMA binding pose.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-79) · [Files](../Relaxed/79_Cilta-cel) · [Research article](https://doi.org/10.1186/s13045-018-0681-6)

## 80  Lecanemab · Anti-Aβ IgG

Computational model · Composition

**What limits a direct AF3 prediction?**  AF3 can model antibody fragments and selected Aβ peptides. An input built around the 7Q4B fibril fixes one antigen arrangement and cannot directly establish which epitope spacings permit bivalent engagement across heterogeneous soluble protofibrils.

**Background**  Lecanemab is a monospecific antibody against aggregated amyloid-β. Its two arms may encounter different epitope spacings across aggregate forms.

**Challenge**  A brain-derived Aβ42 fibril provides one antigen arrangement. Soluble protofibrils can present different surfaces, so a single filament leaves the binding geometry underdetermined.

**Model and scope**  The unbound antibody uses ABodyBuilder2 variable domains and omits Fc glycans. A separate Aβ42 fibril is included. The binding interface remains open.

**Evidence and limitations**  The IgG model has two heavy–light and two hinge disulfides linking its four chains. The separate 7Q4B fibril supplies a structural comparison. Bivalent occupancy requires a mapped binding interface.

[Rotation](https://llm4bio.github.io/blog/llm-build-molecule-structures/#case-80) · [Files](../Relaxed/80_Lecanemab) · [Research article](https://doi.org/10.1007/s13311-022-01308-6)
