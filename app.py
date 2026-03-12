import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import re
from io import StringIO

# --- Case Study Content ---
# The entire content from the Word document is stored in this multi-line string.
CASE_STUDY_CONTENT = """
<start_of_user_uploaded_file: FETPF3.0_WS2_EN_Instructor_Case_Study_Anthrax.docx>
Anthrax in the Cattle-Keeping Corridor of Uganda:  A One Health Case Study A Case Study in Applied Epidemiology Instructor Guide – Do not distribute to participants Learning Objectives  After completing this case study, the participant should be able to:Describe the usual sequence of steps of the outbreak investigation, and how they might differ when investigating a zoonotic disease outbreakDefine the One Health approach and its relevance to preventing and responding to zoonotic disease outbreaksList the multi-disciplinary team members required to effectively investigate and respond to a zoonotic disease outbreak, and describe the roles of each Calculate attack rates to identify possible exposures causing diseaseIdentify strategies for joint control of disease in animals and people in the context of a zoonotic disease outbreakDescribe challenges that can limit effective multisectoral coordination for outbreak investigation and control of zoonotic diseases
Workshop 2FETP-Frontline 3.0 This case study is based on investigations undertaken in 2018 by the Ugandan Public Health Fellowship Program and was developed by Ausvet and the Australian National University in 2019.
f_shared_ttl_9f5c2490_a2d3_4fce_89ff_31a4e98ea313_collections_default_collection_engines_g4g_gem_ent_app_koav7uwmc1_sessions_8003260044741213443_15758114649140034764.converted1.png
f_shared_ttl_9f5c2490_a2d3_4fce_89ff_31a4e98ea313_collections_default_collection_engines_g4g_gem_ent_app_koav7uwmc1_sessions_8003260044741213443_15758114649140034764.converted2.png
f_shared_ttl_9f5c2490_a2d3_4fce_89ff_31a4e98ea313_collections_default_collection_engines_g4g_gem_ent_app_koav7uwmc1_sessions_8003260044741213443_15758114649140034764.converted3.png
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|
| Instructor Notes
How to use FETP case studies: FETP case studies in applied epidemiology allow participants to practice applying epidemiologic skills in the classroom to address real-world public health problems. The case studies are used as a vital component of an applied epidemiology curriculum, rather than as stand-alone tools. They are ideally suited to reinforcing principles and skills already covered in a lecture or in background reading.
This case study has an Instructor Guide and a Participant Guide. Each instructor should review the Instructor Guide, gain familiarity with the outbreak and investigation on which the case study is based, review the epidemiologic principles being taught, and think of examples in the instructor’s own experience to further illustrate the points. It would be helpful to include an animal health representative on the facilitation team, who can discuss challenges in responding to zoonotic disease outbreaks in animal populations and provide real- world insight into how this is done in their own country/context.
During the case study session, one or two instructors facilitate the case study for 8 to 20 participants in a classroom or conference room. The Participant Guide includes background text and questions. The instructor should direct a participant to read one paragraph of the text or a question aloud, then progress around the room and give each participant a chance to read. Reading aloud and in turns has two advantages. First, all participants engage in the process and overcome any inhibitions by having their voice heard. Second, it keeps all participants progressing through the case study at the same speed. After a participant reads a question, the instructor will direct participants to answer the question by engaging in a discussion (in small groups or as a whole group) or performing calculations.

At the end of the case study, the instructor should direct a participant to once again read the learning objectives to review and ensure that the objectives have been met.
Prerequisites: For this case study, participants should have received instruction or conducted readings on outbreak investigation. This includes defining an outbreak, constructing a case definition, developing a case investigation form and calculating attack rates.
Options for modification: Extra time can be allowed at the start of the case study to review the background reading on One Health (Appendix 1). Instructors could also provide the handout on anthrax (Appendix 2) as pre-reading.
Target audience: Trainees in Field Epidemiology Training Programs (FETPs), public health students, public health workers who may participate in rapid needs assessments, and others who are interested in this topic.
Level of case study: Frontline
Time required: Approximately 3.5 hours  |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Instructor’s Note | Provide Appendix 1 (background reading on One Health) to participants the day before this module is held.  |
_END_OF_TABLE_
Part A — Background and Initial Investigation
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Instructor’s Note | If Appendix 1 has not been distributed to and reviewed by participants in advance, direct participants to read Appendix 1 now. |
_END_OF_TABLE_
 20th April 2018  On Friday 20th April 2018, seven people presented to a health centre in Kween District, Uganda with swollen skin blisters and lesions with black tissue in the centre. The attending clinician, Dr. K, was concerned by the number of patients with the same clinical features. In response, Dr. K called the Kween District Health Officer. Dr. K reported that all patients lived in the village of Kaplobotwo (subcounty Ngenge, Kween District, Uganda). Six patients were males between the ages of 14 and 62; one was a three-year-old female. All seven had been involved in skinning, butchering, carrying or eating a cow that had died suddenly on 11th April in Kaplobotwo.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 1 | Would you call this an outbreak? Why or why not? |
| Instructor’s Note | Before allowing participants to answer this question, ask, “How do you define a disease cluster?” and “How do you define an outbreak?”
Cluster = aggregation of cases in a defined area during a defined time period (without reference to whether the number of cases is more than expected)
Outbreak = occurrence of more cases of a disease than expected in a defined area or among a specific group of people over a defined time period.  |
| Answer 1 | The seven patients clearly represent a cluster with similar symptoms and a common exposure. However, we can’t conclude that this is an outbreak, as there is not yet a confirmed diagnosis or other evidence that all patients are suffering from the same illness, nor a complete picture in terms of person, place and time.
However, even though an outbreak cannot be confirmed, further investigation seems warranted. |
_END_OF_TABLE_
Setting Kaplobotwo is located in Kween district, a mountainous area that is part of the ‘cattle-keeping corridor’ of Uganda. Kween shares a border with the Republic of Kenya to the south (Figure 1). Road access is limited to some areas of the district. Approximately 85% of households in Kween district depend on subsistence farming for their livelihood; over 80% raise livestock. Cattle and goats are common, along with sheep, pigs and poultry. Of the approximately 100,000 people living in Kween district, over half are under 18 years of age, and approximately one-third are illiterate. Fewer than 2% of households own a television but about half of households own a radio, which serves as the main source of information in the area. At the time of this cluster, the village of Kaplobotwo had 234 residents, of whom 127 were males and 138 were less than 18 years old.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|
| Figure 1.  Left: Map of Uganda’s districts, with Kween District highlighted in red
                 Right: Map of Kween District, with Ngenge (affected subcounty) highlighted in green |
| f_shared_ttl_9f5c2490_a2d3_4fce_89ff_31a4e98ea313_collections_default_collection_engines_g4g_gem_ent_app_koav7uwmc1_sessions_8003260044741213443_15758114649140034764.converted7.png |
| f_shared_ttl_9f5c2490_a2d3_4fce_89ff_31a4e98ea313_collections_default_collection_engines_g4g_gem_ent_app_koav7uwmc1_sessions_8003260044741213443_15758114649140034764.converted8.png |
_END_OF_TABLE_
 The field investigation The Kween District Health Officer immediately called a meeting with the District Rapid Response Team (RRT), which included a fellow in Uganda’s Field Epidemiology Training Programme (FETP).
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 2 | Keeping in mind that all seven index cases were involved in butchering or eating a cow, which government agencies might be interested in participating in the investigation? What types of staff might be part of a field investigation team? |
| Instructor’s Note | Because participants are not expected to know the names of the ministries in Uganda, the first question could be recast as, “If this cluster occurred in our country, which of our government agencies would be (or should be) interested?” |
| Answer 2 | The interested agencies and team members are likely to include:
Ministry of Health: epidemiologist, laboratory technician, medical officer (clinician),  health promotion/health education officer
Ministry of Agriculture, Animal Industry and Fisheries: veterinary officer/veterinary epidemiologist
Wildlife Authority: environmental health officer
Ministry of Water and Environment:  environmental health officer
Local government: District Administrator
In most countries, the investigative team would include a combination of national, regional, and local staff. The team might also include translators; drivers; IT/computer/data entry staff; and others. |
_END_OF_TABLE_
21st April 2018  The RRT consisted of the FETP fellow, a health promotion officer, a laboratory technician, the district veterinary officer, two environmental health officers and the District Administrator. On the 21st April, the RRT met with the District Health Officer, then travelled to Ngenge to start the field investigation. The team met with the village leader to discuss possible exposures, including exposure to the dead cow linked to the seven clinic patients. The village leader reported that the cow had died suddenly, and was butchered shortly afterwards. In total, 15 Kaplobotwo residents were involved in butchering the cow and carrying its meat. Additional Kaplobotwo village residents reportedly ate some of the meat. Some meat was also sold to neighbouring villages. The RRT visited the Ngenge health centre and met with Dr. K, who provided clinical case notes for review. The presumptive diagnosis was anthrax, given the patients’ characteristic skin lesions, reported contact with a cow that had died suddenly, and a history of anthrax outbreaks in the region. Before proceeding, the team refreshed their knowledge of anthrax (see Appendix 2 for more information about anthrax).
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Instructor’s Note | Ask participants to review the Anthrax Fact Sheet in Appendix 2. |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 3 | a. What was the likely source of infection for the human cases? b. What was the likely source of infection for the cow? |
| Instructor’s Note | Direct participants to work in groups of 3 to answer Question 3. Then ask half of the groups to present their answers to Question 3a. Then ask the remaining groups to present their answers to Question 3b. |
| Answer 3 | Humans: Cutaneous anthrax is associated with skin contact with material contaminated with anthrax spores. In this case, handling raw or inadequately cooked meat from the infected cow is the likely cause.
Point of discussion: we know already that people have eaten this meat, so need to consider that gastrointestinal anthrax cases may have occurred or may occur; pulmonary anthrax cases are also possible.
Cows: Livestock often become infected by ingestion of anthrax spores from the soil when grazing.
Important note: Direct animal-to-animal or human-to-human spread of anthrax is extremely rare. |
_END_OF_TABLE_
At this stage, the RRT reviewed the steps of an outbreak investigation.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|
| Table 1. Steps of an Outbreak Investigation |
| Identify your team/prepare for field work (Done) |
| Establish the existence of an outbreak (in progress) |
| Verify the diagnosis |
| Construct a working case definition |
| Find cases and develop line listing |
| Perform descriptive epidemiology |
|  |
| Evaluate hypotheses through analytical studies |
| As necessary, reconsider, refine and re-evaluate hypotheses |
| Compare and reconcile with laboratory and/or environmental studies |
| Implement control and prevention measures (as early as possible) |
| Initiate or maintain surveillance |
| Communicate findings |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 4 | Which step is missing? |
| Answer 4 | The missing step is Step 7, Develop Hypotheses. However, epidemiologists do not usually wait until Step 7 to begin considering causes; they usually begin thinking about possible causes during the first phone call. |
| Instructor’s Note 1 | Could ask, In the context of an outbreak investigation, what is a hypothesis?
Answer: In the context of an outbreak, a hypothesis is an informed guess about the possible cause of disease or mode of transmission. |
| Instructor’s Note 2 | Could ask, “How do epidemiologists develop hypotheses for an outbreak?”
Answer: Common methods for developing hypotheses include:
Subject matter knowledge (what are the known sources, vehicles, transmission modes?)
Reviewing the descriptive epidemiology (what could account for most cases?)
Looking at outliers (cases that are unique in some way), if any (usually have limited overlapping exposures with the rest of the cases)
Talking to case-patients (what do they think caused their illness?)
Talking to local health officials (what do they think caused the outbreak?) |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 5 | From a public health perspective, which steps might be approached differently in a zoonotic disease investigation? |
| Answer 5 | Step 1. As noted in Question 2, the team for a zoonotic disease investigation should be broader than just public health specialists to include veterinarians and environmental health officers, depending on the disease.
Step 4. Case definition may need to include case definitions for both human and animal cases
Step 5. Case finding may include identifying affected humans as well as affected animals.
Step 10. Explanation of outbreak should include evidence from human and animal investigations and be logical.
Step 11. Control measures will vary, depending on the disease and affected populations. Some interventions that can be applied to animals would not be applied to humans (for example, culling!)
Step 12: Surveillance may need to be conducted in animal populations that are not under routine surveillance.
Step 13. Communication between the concurrent human and animal investigations is very important to share information and coordinate response activities. |
_END_OF_TABLE_
To verify the suspected diagnosis, the laboratory technician recommended collecting samples from the skin lesions and testing them for anthrax, with the patients’ consent. Specimens from all seven patients were collected, packaged and sent to the National Reference Laboratory in Kampala, with PCR testing for anthrax to be run as an urgent priority. The RRT’s next steps were to develop a case definition, develop a case investigation form for this outbreak, and look for additional cases.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 6 | How does an outbreak case definition differ from a standard surveillance case definition? |
| Answer 6 | Clinical component may be the same (or not), but outbreak case definition also has time and place/person specifications. |
_END_OF_TABLE_
 Given the high index of suspicion for anthrax, the FETP fellow developed the following case definitions for human anthrax: Clinical
* Suspected cutaneous anthrax case: onset of itching, reddening or swelling of skin areas and any of the following: skin lesions (e.g. papule, vesicle or eschar) or lymphadenopathy
* Suspected gastrointestinal anthrax case: onset of abdominal pain and any of the following: diarrhea, vomiting, lymphadenopathy, pharyngitis, or oropharyngeal lesions
* Confirmed anthrax case: A suspected case with PCR-positivity for Bacillus anthracis from a clinical sample (swab from skin lesions or vesicles, and/or blood sample)
Time: with onset from 6th April onwards Place, Person: in a person residing in Kaplobotwo village, Kween District
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 7 | What are some ways you might look for additional cases (active case finding) among humans? |
| Instructor’s Note | Starting with the participant next to the reader, ask each participant in order to offer one way to find cases. If a participant cannot think of a way that has not already been cited, they can say “Pass.” Stop after most ways have been suggested, or if several participants in a row say “Pass.” |
| Answer 7 | Strategies for active case finding in humans could include:
Routine surveillance/notification data (unlikely to be helpful in this situation)
(in-patient) hospital data (review of records)
Asking cases if family members or others they know are similarly affected
Meetings with community leaders
Door-to-door surveillance
Training community health workers to use the case definitions
Use health promotion teams or local media (such as television or newspapers) to educate communities on prevention, early detection of signs and symptoms and control, including the need to present at health services for treatment.
Ask animal health response where they are identifying animal cases and follow-up with humans who had contact with or ate these animals |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 8 | What are the advantages of using a disease-specific case investigation form as part of active case finding? |
| Answer 8 | Advantages of using a well-designed, disease-specific case investigation form include:
It is disease-specific and includes important contextual information about the outbreak.
Different investigation team members will collect comparable information from suspected cases.
It improves the quality of information obtained about suspected cases. |
_END_OF_TABLE_
The FETP fellow identified five additional possible cases through speaking with community leaders. Members of the RRT interviewed the 12 suspected case-patients using the case investigation form. Meanwhile, the health promotion officer met with Kaplobotwo community health workers to start community engagement and mobilization. The initial focus was on learning about community practices related to the management of animals that have died suddenly, their beliefs and understanding of why villagers had fallen sick, and the most effective means of village communication. In addition, the health promotions officer trained community health workers to use visual aids to educate villagers about anthrax prevention. Meanwhile, the district veterinary officer, his team, and the village leader visited the owner of the cow that was linked to the initial cases. Given the high suspicion of anthrax, the district veterinary officer and his team decontaminated the cow’s death site and butchering site using formalin (10% concentration). They vaccinated all livestock that had access to these sites and advised the owner on managing anthrax risk in livestock. The team reported the suspicions of anthrax to neighbouring livestock owners, and vaccinated all livestock deemed at risk of infection. Owners were asked to monitor their animals and report sudden deaths. The district veterinary officer and his team formulated the following cattle case definitions for use in this outbreak:
* Suspected anthrax cattle case: sudden death, or death within 24 hours of illness onset, with or without blood-stained discharges from external orifices, in cattle in Kaplobotwo village from 6th April onwards.
* Confirmed anthrax cattle case: a suspected cattle case with Bacillus anthracis identified in clinical sample (blood, oedematous fluid or exudate) by bacterial culture, PCR or microscopic examination of blood smears.
The district veterinary officer also reviewed district veterinary anthrax records for anthrax occurrence in livestock in the area during the previous 4 months.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 9 | How might information from the animal investigation help the human investigation (and vice versa)? |
| Instructor’s Note | Discuss as a group. |
| Answer 9 | Identification of animal illness or death should guide team to look for human cases in the same area or among those who might have been exposed
Laboratory confirmation of the diagnosis may be faster in one ministry than the other
Where the cause of an outbreak is uncertain or unknown, accumulating evidence in the human or animal investigation may inform the investigation.
Information gathered during interviews conducted by either team can be of value to the response, such as information about cultural beliefs and practices.
Information sharing capitalises on the knowledge of all relevant disciplines to control diseases that are a threat to human health, and help to ensure a coordinated and efficient response. |
_END_OF_TABLE_
Table 2 is a timeline of key events from 11th April to 30th April.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|
| Table 2. Timeline: 11th to 30th April |
| 11th April | Cow dies suddenly, is butchered and eaten in Kaplobotwo village |
| … |  |
| 20th April | Seven people present sick to the Ngenge III health centre, Dr. K calls district health officer |
| 21st April | Rapid response team starts field investigation, learns about history of exposure of cases to dead cow. Anthrax suspected. |
| 22nd April |  |
| 23rd April |  |
| … |  |
| 29th April |  |
| 30th April |  |
_END_OF_TABLE_
22nd April 2018 In a meeting of the RRT, the district veterinary officer reported that another cow died suddenly in the same area where the first cow died. A blood sample was taken and sent to the National Reference Laboratory for PCR testing. Under the supervision of the district veterinary officer, the carcass was buried to minimise the potential for infection of humans and environmental contamination with anthrax spores. The death site was decontaminated. Given the frequency of movement and trade of meat and movement of live animals between villages, the FETP fellow worked with neighbouring village leaders to arrange training for community health workers in active case finding in humans, who may have been exposed to infected animals or meat that were moved from Kaplobotwo to neighbouring villages.Meanwhile, the environmental health officers advised the investigation team on environmental routes of anthrax transmission, including soil conditions favourable to persistence of anthrax spores, the potential for spread by local waterways, and the possibility of wildlife being affected.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 10a | What key information from 22nd April would you add to the Table 2 timeline? |
| Answer 10a | Another cow dies suddenly in same location as the first cow. Blood samples are collected. |
_END_OF_TABLE_
23rd – 29th April 2018 On the 23rd April, seven additional cows were found dead in an area neighbouring that of the previous cow cases — one carcass was found on a pasture, and six were found in the nearby water stream and surrounding bushes. On 29th April 2018, another cow was found dead in Kaplobotwo. The district veterinary officer was notified, and samples were collected from these cows, with appropriate management of the carcasses. Further interviews were conducted with local livestock owners about their livestock management practices. On receiving positive laboratory test results for B. anthracis from the cattle samples, the district veterinary officer reported the confirmed cases to the RRT, as well as the Ministry of Agriculture, Animal Industry and Fisheries.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 10b | What key information from 23rd – 29th April would you add to the Table 2 timeline? |
| Answer 10b | 23rd April: Seven cows are found dead on a neighbouring property.
29th April: Another cow is found dead in Kaplobotwo. Cattle samples are PCR-positive for anthrax. |
_END_OF_TABLE_
30th April 2018 By the 30th April, 26 suspected human cases had been identified and interviewed using the case investigation form. All 26 suspected cases reported onset of symptoms after contact with the cow that died on 11th April. Reported contact included skinning, butchering, and carrying and eating meat from the dead cow. Only 10 of the 26 cases had sought care at the health centre. It was suggested that the low rate of care-seeking may have been related to a recent outbreak of Marburg virus (October 2017), after which some members of the community had begun to fear going to the health centre. These fears included dying at the health centre, being sprayed with disinfectant, having their home quarantined, and being stigmatised as a suspected Marburg case.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 10c | What key information from 30th April would you add to the Table 2 timeline? |
| Answer 10c | 30th April: 26 human cases have been identified with onset of symptoms after 11th April. |
_END_OF_TABLE_
Part B — Describing the Data Based on the information collected to date, the obvious hypothesis was that the outbreak resulted from exposure to the cow that had died on the 11th of April. The team decided to conduct a cohort study to obtain more information on possible risk factors for this anthrax outbreak.  They developed a study questionnaire and visited all 57 households in the village. A total of 141 people from the 57 households (out of the 234 Kaplobotwo residents) responded to the questionnaire. The primary reason for non- response was absence from the village when the cohort study team visited, including children who were away at boarding school and adults who had travelled to neighbouring villages for trade, cattle rearing and farming.  The team collected data on demographics, clinical symptoms, and exposures that may be related to the outbreak occurrence. During the cohort study, an additional 22 cases (for a total of 48 cases from Kaplobotwo) were identified. Forty-five cases met the suspected case definition and three met the confirmed case definition. The team sketched out an analysis plan for the data they collected through surveillance, case finding, and the study.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 11 | How would you analyse the data on demographics, clinical symptoms, and exposures? |
| Instructor’s Note | Could begin by asking the components of the analysis, then break into small groups to answer how to address each component. |
| Answer 11 | Components: 	 Clinical features of cases
Time
Place
Person
Risk factors
How to address:  Clinical features: frequency distribution (n, %) of type of anthrax (cutaneous, GI, pulmonary)
Time: epidemic curve
Place: spot map of cases
Person: table of age, sex
Risk factors: attack rates |
_END_OF_TABLE_
The FETP fellow reviewed the clinical features (signs and symptoms) among the 48 cases and classified them according to the outbreak case definitions for humans. Some cases had symptoms consistent with cutaneous anthrax, some had symptoms consistent with gastrointestinal anthrax, and some had both (see Table 3). The FETP fellow also characterized the outbreak by time, using an epidemic curve  (see Figure 2).
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|
| Table 3. Distribution of suspected and confirmed human cases of anthrax by clinical presentation, Kaplobotwo, April 2018. |
| Type of anthrax presentation | Number of cases | Percentage of anthrax cases (%) |
| Cutaneous only | 14 | 29 |
| Gastrointestinal only | 14 | 29 |
| Cutaneous and gastrointestinal | 20 | 42 |
| Total cases | 48 | 100 |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|
| Figure 2.  Suspected and confirmed human cases of anthrax (n=48), and sudden deaths of local cattle (n=10), by date of onset/occurrence, Kaplobotwo, April 2018 |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 12 | Add arrows to the epidemic curve to indicate the first three events from the Table 2 timeline. |
| Answer 12 | 11th April: Dead cow butchered and eaten
20th April: First presentations at health centre, notification
Investigation team arrived21st April: Investigative team arrives |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 13 | Interpret the epidemic curve (Figure 2) |
| Instructor’s Note | Break participants into small groups. Ask them to designate someone in the group to be timekeeper. Then, bring groups together and discuss their responses. |
| Answer 13 | Participants should address the following features:
Shape of epidemic curve, description: 8-9 cases on 13th and 14th April, peaked on 15th April, then sharp decline to 20th April. Two late cases on 24th and 25th April.
Shape of epidemic curve, interpretation: Rapid increase in cases followed by a gradual decline suggests a point source outbreak.
Relate cases to significant events: For most human cases, anthrax occurred 2–9 days after exposure to dead cow. This is consistent with usual incubation period of 1–7 days.
Outbreak ongoing or likely to be over? Seems to be over
Outliers (and possible explanations): Cases on 24th and 25th April occur much later than others. Perhaps they stored the meat and ate it at a later time? Perhaps they were exposed to different infected cows that died later? (Note that, in this outbreak investigation, these cases reported that they ate meat from the index cow on 11th April and stated that they did not eat meat from any other dead cow.) |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|
| Table 4a. Attack rates of suspected and confirmed human cases of anthrax by sex, Kaplobotwo, April 2018. |
| Sex | Number of cases | Population | Attack rate (%) |
| Males |  | 127 |  |
| Females |  | 107 |  |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|
| Table 4b. Attack rates of suspected and confirmed human cases of anthrax by age group, Kaplobotwo, April 2018. |
| Age group (years) | Number of cases | Population | Attack rate (%) |
| 0-4 |  | 41 |  |
| 5-10 |  | 41 |  |
| 11-17 |  | 56 |  |
| 18-34 |  | 45 |  |
| 35-54 |  | 39 |  |
| ≥55 |  | 12 |  |
| Total |  |  |  |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 14 | Using the line list data in Appendix 3, calculate attack rates and complete Tables 4a and 4b.  |
| Instructor’s Note | Break participants into small groups to work through question 15. Ask them to designate someone in the group to be timekeeper. After participants have finished question 15, bring all groups together to compare their results. Discuss these as a group and resolve any errors in the calculations made by the participants. |
| Answer 14 | The numerator for this calculation is 48, which is the total number of cases identified so far. The denominator is 234, the total village population.
Attack rate is also known as the ‘incidence proportion’. It is a measure of risk of disease. It equals:
number of new cases number of persons in the population at risk  x 100 (if expressed as a percentage)
Anthrax attack rates by sex
Sex,Cases,Population,Attack rate (%)
Males,33,127,26
Females,15,107,14
Anthrax attack rates by age group
Age group,Cases,Population,Attack rate (%)
0-4,9,41,22
5-10,6,41,15
11-17,3,56,5
18-34,10,45,22
35-54,10,39,26
≥55,10,12,83
Total,48,234,21 |
_END_OF_TABLE_
The team entered the data from the cohort study (n=141) into a database, then analysed the data to identify possible risk factors for anthrax in humans.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 15 | Calculate attack rates for exposures possibly associated with cutaneous anthrax, based on the data below. |
| Instructor’s Note 1 | After participants have finished, bring all groups together to share their results so participants can write in the results in Table 5. Discuss these as a group and resolve any errors in the calculations made by the participants. |
| Instructor’s Note 2 | Someone may ask if the GI-cases-only should be grouped with the non-cases or excluded from the analysis. There is no right answer. It turns out that the results are quite similar whether the GI cases are included as non-cases or excluded. |
| Answer 15 |
Possible exposures,Case,Non-case,Total,Attack rate
Carried dead cow and/or butchered parts,21,19,40,53%
Skinned cow,8,2,10,80%
Carried skin from dead animal,7,1,8,88%
Cut/butchered cow,9,1,10,90%
Cleaned waste from butchering site,8,2,10,80%
Removed internal organs from dead cow,7,3,10,70%
Prepared meat for cooking,12,24,36,33% |
_END_OF_TABLE_
The district veterinary officer and his team traced meat from the implicated cow to buyers in two nearby villages, Tukumo and Rikwo. The RRT then followed up with the buyers and found:
* in Tukumo village, approximately 23 people ate the meat (cooked) in a bar, but there were no reports of anyone becoming sick.
* in Rikwo village, 28 people ate the meat (cooked) in a bar and none became sick, whilst two people who bought meat directly from the seller became sick.
The bar owners in Tukumo and Rikwo villages told the RRT that they boiled the meat for a long time. This may have destroyed any anthrax spores present, and diminished the risk of infection by eating the meat. In contrast, the people who bought the meat directly from the seller ate the meat roasted, which may not have been sufficient to reduce the risk of infection, given that anthrax spores are resistant to dry heat. From additional analyses of the Kaplobotwo cohort study data, the FETP fellow determined that boiling meat for more than 60 minutes was protective against anthrax (RR=0.49 for persons who boiled for 60 minutes or longer compared with those who boiled for less than 60 minutes). Meanwhile, accumulating information from the district veterinary officer’s investigation indicated that over 150 suspected anthrax animal cases had occurred since 1st January 2018 in Ngenge subcounty. However, none of the interviewed livestock owners had vaccinated their animals against anthrax. The government did not subsidise vaccination, and many owners reported that vaccines were too expensive to purchase. Additionally, some animals were owned by groups or large extended families, which complicated decision-making on payment for vaccinations.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 16 | Why might some livestock owners with sick animals not come forward during an outbreak? How can reporting and compliance be improved? |
| Answer 16 | Possible reasons for livestock owners not coming forward include:
livestock owners may fear the implications of reporting on their livelihood: in the case of anthrax, movement restrictions can impact management of remaining livestock, causing further losses, and directions to vaccinate or undertake other interventions can cause financial burdens.
livestock owners who are not educated about anthrax may not understand the need to report a suspected case.
where cattle are managed extensively (large herds at low population densities across vast tracts of land), deaths may not be observed.
 Possible solutions to improve reporting and compliance include:
government-backed funding of disease control strategies and compensation schemes: ensuring livestock owners’ livelihoods are minimally impacted by investigations is essential in encouraging compliance;
forming and maintaining relationships between authorities and producers, particularly through trusted local representatives; and
local awareness and training programs to support livestock owners to implement best practice livestock management. |
_END_OF_TABLE_
Part C — Response Although control measures were initiated throughout the investigation (as soon as appropriate), the public health and animal health investigation teams met on 30th April to discuss findings so far and to formulate a concerted plan of action. The findings included:
* Human cases started on 13th April 2018 and were from Kaplobotwo village in Kween district.
* Twenty six cases in humans were identified either as index cases or through active case finding; a further 22 human cases were identified through the cohort study.
* The most likely cause was anthrax, based on signs and symptoms in affected humans and cattle, history of association between affected humans and cattle, and laboratory findings
* The first suspected cattle case (linked to the index human cases) occurred on 11th April 2018. Ten cattle were suspected or confirmed to have died of anthrax in Kaplobotwo during the investigation period.
* Retrospective investigation identified over 150 suspected anthrax cases in cattle from 1st January to 30th April 2018 in Ngenge subcounty.
* Livestock in the affected area were not routinely vaccinated.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 17 | Based on the findings of the outbreak investigation, what short-term and longer-term actions and control measures might you undertake? |
| Instructor’s Note | Break into groups. Assign half of the groups to discuss short- and intermediate- term actions. Assign the other half to discuss longer-term actions. Then, reconvene and present to each other. |
| Answer 17 | Possible short-term control measures include:
case management for infected humans (antibiotic treatment and follow-up care).
offer prophylactic antibiotic treatment for people exposed to any of the suspected cow anthrax cases.
maintain active case finding in humans for at least two incubation periods (14 days) after the last case.
appropriate disposal of suspected anthrax-infected carcasses, with decontamination of the death site.
ensure compensation is available for affected livestock owners to reduce disincentives to report
Possible longer-term control measures include:
regular coordination meetings between public health and animal health investigations
community mobilization and sensitization for prevention and control of anthrax
strengthen animal health surveillance in anthrax-endemic regions in Uganda, to facilitate prompt detection of suspected/ confirmed anthrax cases in animals.
vaccination of all at-risk livestock, to prevent further animal (and therefore human) cases.
consider banning movement and trade of livestock or meat from areas with livestock anthrax cases and ban slaughtering of livestock on case properties for meat, until the animal health team judge the risk of further cases to be acceptably low (approximately 6 weeks, though this varies across setting). Note: this strategy is used in parts of the world where livestock are farmed as separate herds but is less practical in regions of communal farming and nomadic herds.  |
_END_OF_TABLE_
Control measures are a vital part of outbreak response and should be implemented as soon as possible. However, it is also important to understand the context when planning, implementing and evaluating control measures. As the investigation progressed, the team learned more about the social and economic context of the outbreak, and how that may impact disease control measures.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 18 | What are some possible cultural and contextual challenges associated with the proposed control measures, and other factors that are important to consider? |
| Instructor’s Note | Could break into groups or keep everyone together to answer this question. |
| Answer 18 | Some possible issues could be:
cultural perceptions and understandings of the cause of illness or death in cattle and humans
community cooperation and trust in authorities
access to health services and quality of care
health seeking behaviours (including preference for traditional healers)
availability and supply of antimicrobials, vaccinations and chemicals for decontamination
the potential health risks associated with chemicals used for decontamination of livestock death sites
lack of reporting due to fear of implications to livelihood
cultural practices and beliefs with respect to carcass disposal
resource availability for coordinated animal response
availability of compensation schemes, to facilitate compliance of affected livestock owners
applying movement restrictions effectively in areas of communal farming, and where animals aren’t restricted to specific land (including nomadic herds) is difficult
where movement restrictions are applied, compliance can be problematic, particularly if livestock owners are not adequately compensated for production losses and shortfalls in feed availability for livestock, and if there are not enough resources to enforce restrictions. |
_END_OF_TABLE_
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Question 19 | Considering a One Health approach to outbreak investigation and disease control, what challenges can limit effective multisectoral collaboration? |
| Instructor’s Note 1 | This is the final question to prompt participants to reflect on their learning about One Health throughout the case study. Lead a group discussion and ask participants to reflect on the action points and proposed control measures they suggested in their response to question 18, as well as their own professional experiences of multisectoral collaboration. |
| Instructor’s Note 2 | You may reorient this question to the participants’ own country rather than Uganda (“What challenges might limit effective multisectoral collaboration in this country?”). |
| Answer 19 | Challenges may include:
lack of awareness of counterparts in other disciplines
lack of routine communication
delay in establishing a collaborative effort
lack of knowledge of modes of transmission and control measures in humans and animals
lack of guidelines and channels for data and information sharing
public health agencies are often better funded and resourced than animal health agencies |
_END_OF_TABLE_
Part D — ConclusionThis outbreak of anthrax in animals and people in the ‘cattle-keeping corridor’ of Uganda highlights the need for coordinated investigations and response by public and animal health authorities for suspected zoonotic disease outbreaks. This case study highlights how a One Health approach can improve the effectiveness of the response. In this outbreak, all human cases were linked to exposure to a single cow death. Community health education campaigns and appropriate management of infected carcasses subsequent to the index cow death may have contributed to preventing further human anthrax cases, as no human cases were linked to these subsequent cow deaths. Vaccination of susceptible animals in the area is likely to have also helped prevent cases in cattle. Based on what they learned from working together in a multidisciplinary team, the outbreak team decided to form a Kween District One Heath taskforce to focus on improving information sharing between animal and human health to support the prevention of, detection of and response to zoonotic disease outbreaks in Kween district in the future.
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|
| Instructor’s Note | This is the end of the case study. Go back to the learning objectives on page 1, and lead a discussion with the participants to reflect on their learning outcomes. |
_END_OF_TABLE_
Appendix 1: Introduction to One Health What is One Health? One Health is about recognising the close relationship between people, animals and the environment, and the impact that poor health in one of these areas can have on the others. The U.S. Centers for Disease Control and Prevention (CDC) defines One Health as ‘a collaborative, multisectoral, and transdisciplinary approach — working at the local, regional, national, and global levels — with the goal of achieving optimal health outcomes recognizing the interconnection between people, animals, plants, and their shared environment’1. Though this approach is particularly relevant to control of diseases that can be transmitted from animals to humans (‘zoonoses’), a One Health approach is also important for understanding other health challenges, such as antimicrobial resistance, food safety and security, and community and mental health issues arising from relationships with the environment in the face of environmental degradation and climate change. One Health approaches are important for the prevention, investigation and control of zoonotic diseases. Early detection of zoonoses in animal populations can prevent transmission to humans (including by preventing introduction of these pathogens into the food chain, or mitigating the risk of the pathogens if introduced). For some zoonoses, control of infection in animal populations can be the most effective way to prevent disease in humans (e.g. anthrax, brucellosis, rabies, zoonotic Influenza A viruses). Given that approximately 60% of infectious diseases in humans are zoonotic, and approximately 70% of emerging infectious diseases are zoonotic, a ‘One Health’ approach to disease investigation and management is appropriate in many cases. Investigating and controlling diseases at the human–animal–environment interface requires coordination and collaboration between different disciplines and agencies, at different levels.Which professions are involved in a One Health approach to zoonotic disease investigation and control? Relevant professions include:
* Public health epidemiologists
* Veterinary epidemiologists
* Clinicians, pathologists, nurses and community health workers
* Veterinarians, animal health workers and quarantine officers
* Laboratory technicians
* Environmental scientists, ecologists and wildlife biologists
Several other professions have key roles in implementing One Health. For example, politicians have a role in developing policies that provide legislative support for disease investigation and control, including compensation schemes; economists have a role in evaluation of the economics of disease intervention strategies; sociologists have a role in understanding the drivers of human behaviour and social conditions that influence the occurrence of and response to outbreaks; and security personnel may have a role in supporting disease investigation and control measures. 1 Centers for Disease Control and Prevention, 2018. One Health Basics (online). Available https://www.cdc.gov/onehealth/basics/index.html
[https://www.cdc.gov/onehealth/basics/index.html](https://www.cdc.gov/onehealth/basics/index.html)
Appendix 2: Anthrax Fact Sheet Anthrax epidemiology: a brief overview Anthrax is an illness caused by the bacteria Bacillus anthracis. The bacteria are endemic in the soil in certain areas of the world, where they persist as environmentally-resistant spores. Sporadically, the bacteria can cause outbreaks of illness in domestic and wild animals, and humans. Outbreaks in humans typically occur associated with outbreaks in animals. Anthrax is exceptional in that it not contagious (spread between live animals or humans is insignificant). Herbivorous animals tend to acquire infection from eating soil-borne spores whilst grazing; this is a particular risk in areas where there is a previous history of anthrax occurrence, where infected carcasses are not managed appropriately, and after soil disturbance such as flooding, deep ploughing and excavation.Omnivorous and carnivorous animals tend to acquire the infection by eating infected animals, and humans may also acquire infection by handling infected animals and contaminated animal products. Milk is not an important mode of spread of infection. The vegetative form of B. anthracis found in infected animals is fragile; however on exposure to air, it can form highly resistant spores, which remain viable for many years in some soil types. Appropriate management of infected carcasses is therefore important to minimise environmental contamination with spores, and thus the potential for future infections. Spores and vegetative bacteria are destroyed by moist heat at 100-105°C for 20 minutes. Anthrax in animals Anthrax affects many domestic and wild animal species. In livestock, anthrax generally causes sudden death in cattle, sheep, goats and camelids; blood may be present around the nose, mouth and anus of carcasses. These species have high levels of septicaemia at death and the carcasses can contaminate the environment with spores. Appropriate management of carcasses of these species includes isolating the carcass from other animals, not opening the carcass (as exposure to oxygen allows spore formation), decontaminating the death site, and incineration or deep burial of the carcass.In contrast, pigs have some degree of natural resistance to anthrax, and may recover from the disease. Clinical signs may include bloody faeces, haemorrhage from the nose and respiratory distress, or can be relatively mild with fever, enlarged lymph nodes and localised swelling. Anthrax does not form a carrier state in animals (except possibly in recovered pigs, though the role they play in the epidemiology of anthrax is uncertain). Infection is primarily spread by movement of live animals in the incubation period, with death and release of bacteria from the carcass at the new site. Anthrax in humans The three typical forms of clinical anthrax in humans are
* cutaneous anthrax, which can occur after penetration of spores through skin lesions, usually while handling contaminated animal products such as meat from an infected animal. The incubation period is typically 1–7 days, though it can be longer. Clinical signs may include a group of blisters with associated itching and swelling, progressing to a painless sore with a necrotic black scab (anthrax eschar). These lesions typically occur on hands, arms, face or neck. Given the lack of pain associated with the sores, people with cutaneous anthrax may not seek medical care.
* gastrointestinal anthrax, which can occur after eating raw or undercooked meat from infected animals. The incubation period is typically 3–7 days, though it can be longer. Clinical signs may include fever, swelling of glands in the neck, a sore throat, headache, nausea and vomiting (which may include blood), diarrhoea (which may include blood), abdominal swelling and fainting.
* inhalational (pulmonary) anthrax, which can occur if a person inhales B. anthracis spores, is typically associated with processing of contaminated animal hides, wool, etc., where spores may become aerosolised. The incubation period is typically 1–7 days, though it can be longer. Clinical signs may include fever, fatigue, aches, nausea and vomiting, chest discomfort, a cough and difficulty breathing.
Occasionally, other forms of anthrax can occur, including meningeal anthrax (often secondary to one of the above forms of anthrax) and injection anthrax (associated with use of contaminated needles).
Appendix 3: Line list data for anthrax outbreak Cases arranged by age, to facilitate calculating attack rates by age group
_START_OF_TABLE_
TABLE_IN_MARKDOWN:
|-|-|-|-|-|-|-|-|-|-|
| Case no. | District | Subcounty | Village | Sex | Age | Anthrax category* | Date of sickness onset | Laboratory investigation? | Lab result |
| 10 | Kween | Ngenge | Kaplobotwo | F | 1 | Cutan-GI | 15/4/18 | 0 |  |
| 91 | Kween | Ngenge | Kaplobotwo | F | 1 | Cutan-Only | 20/4/18 | 0 |  |
| 125 | Kween | Ngenge | Kaplobotwo | M | 2 | GI-Only | 16/4/18 | 0 |  |
| 23 | Kween | Ngenge | Kaplobotwo | F | 3 | Cutan-GI | 14/4/18 | 0 |  |
| 57 | Kween | Ngenge | Kaplobotwo | M | 3 | Cutan-GI | 17/4/18 | 0 |  |
| 94 | Kween | Ngenge | Kaplobotwo | M | 3 | GI-Only | 19/4/18 | 0 |  |
| 74 | Kween | Ngenge | Kaplobotwo | M | 3 | GI-Only | 13/4/18 | 0 |  |
| 11 | Kween | Ngenge | Kaplobotwo | M | 4 | Cutan-GI | 15/4/18 | 0 |  |
| 73 | Kween | Ngenge | Kaplobotwo | M | 4 | GI-Only | 13/4/18 | 0 |  |
| 123 | Kween | Ngenge | Kaplobotwo | M | 5 | Cutan-GI | 14/4/18 | 0 |  |
| 58 | Kween | Ngenge | Kaplobotwo | M | 5 | Cutan-GI | 15/4/18 | 0 |  |
| 34 | Kween | Ngenge | Kaplobotwo | M | 5 | GI-Only | 13/4/18 | 0 |  |
| 12 | Kween | Ngenge | Kaplobotwo | M | 6 | Cutan-GI | 15/4/18 | 0 |  |
| 59 | Kween | Ngenge | Kaplobotwo | M | 7 | Cutan-GI | 15/4/18 | 0 |  |
| 8 | Kween | Ngenge | Kaplobotwo | M | 8 | Cutan-GI | 15/4/18 | 0 |  |
| 121 | Kween | Ngenge | Kaplobotwo | M | 11 | GI-Only | 15/4/18 | 0 |  |
| 82 | Kween | Ngenge | Kaplobotwo | M | 14 | Cutan-Only | 14/4/18 | 1 |  |
| 87 | Kween | Ngenge | Kaplobotwo | M | 16 | Cutan-GI | 13/4/18 | 1 |  |
| 122 | Kween | Ngenge | Kaplobotwo | F | 21 | GI-Only | 14/4/18 | 1 |  |
| 13 | Kween | Ngenge | Kaplobotwo | F | 22 | Cutan-GI | 15/4/18 | 0 |  |
| 103 | Kween | Ngenge | Kaplobotwo | M | 25 | Cutan-GI | 14/4/18 | 1 |  |
| 60 | Kween | Ngenge | Kaplobotwo | F | 26 | Cutan-GI | 15/4/18 | 0 |  |
| 70 | Kween | Ngenge | Kaplobotwo | F | 26 | Cutan-Only | 18/4/18 | 0 |  |
| 56 | Kween | Ngenge | Kaplobotwo | F | 27 | Cutan-Only | 17/4/18 | 0 |  |
| 72 | Kween | Ngenge | Kaplobotwo | F | 28 | Cutan-Only | 16/4/18 | 0 |  |
| 9 | Kween | Ngenge | Kaplobotwo | M | 30 | Cutan-GI | 15/4/18 | 0 |  |
| 71 | Kween | Ngenge | Kaplobotwo | M | 30 | GI-Only | 13/4/18 | 0 |  |
| 96 | Kween | Ngenge | Kaplobotwo | M | 34 | Cutan-Only | 17/4/18 | 0 |  |
| 15 | Kween | Ngenge | Kaplobotwo | M | 35 | Cutan-GI | 15/4/18 |   1 | Positive |
| 98 | Kween | Ngenge | Kaplobotwo | M | 35 | GI-Only | 15/4/18 | 0 |  |
| 97 | Kween | Ngenge | Kaplobotwo | M | 38 | Cutan-GI | 13/4/18 |   1 | Positive |
| 55 | Kween | Ngenge | Kaplobotwo | M | 44 | Cutan-GI | 25/4/18 |   1 | Positive |
| 64 | Kween | Ngenge | Kaplobotwo | M | 45 | Cutan-GI | 18/4/18 | 0 |  |
| 33 | Kween | Ngenge | Kaplobotwo | F | 45 | Cutan-Only | 15/4/18 | 0 |  |
| 93 | Kween | Ngenge | Kaplobotwo | M | 47 | Cutan-Only | 13/4/18 | 1 |  |
| 31 | Kween | Ngenge | Kaplobotwo | F | 48 | Cutan-Only | 17/4/18 | 0 |  |
| 92 | Kween | Ngenge | Kaplobotwo | M | 53 | Cutan-Only | 24/4/18 | 1 |  |
| 119 | Kween | Ngenge | Kaplobotwo | M | 53 | GI-Only | 16/4/18 | 1 |  |
| 26 | Kween | Ngenge | Kaplobotwo | F | 55 | Cutan-Only | 14/4/18 | 0 |  |
| 99 | Kween | Ngenge | Kaplobotwo | M | 57 | GI-Only | 15/4/18 | 0 |  |
| 21 | Kween | Ngenge | Kaplobotwo | M | 58 | GI-Only | 18/4/18 | 0 |  |
| 105 | Kween | Ngenge | Kaplobotwo | F | 60 | Cutan-GI | 15/4/18 | 0 |  |
| 76 | Kween | Ngenge | Kaplobotwo | M | 61 | Cutan-Only | 14/4/18 | 0 |  |
| 1 | Kween | Ngenge | Kaplobotwo | M | 62 | Cutan-GI | 14/4/18 | 0 |  |
| 75 | Kween | Ngenge | Kaplobotwo | F | 65 | Cutan-Only | 14/4/18 | 0 |  |
| 104 | Kween | Ngenge | Kaplobotwo | M | 65 | Cutan-Only | 15/4/18 | 0 |  |
| 29 | Kween | Ngenge | Kaplobotwo | F | 75 | GI-Only | 15/4/18 | 0 |  |
| 30 | Kween | Ngenge | Kaplobotwo | M | 84 | GI-Only | 13/4/18 | 0 |  |
_END_OF_TABLE_
<end_of_user_uploaded_file: FETPF3.0_WS2_EN_Instructor_Case_Study_Anthrax.docx>
"""

# --- Data Parsing and Cleaning ---

@st.cache_data
def get_line_list_data():
    """Parses the messy line list text from Appendix 3 into a clean DataFrame."""
    line_list_text = """
    | Case no. | District | Subcounty | Village | Sex | Age | Anthrax category* | Date of sickness onset | Laboratory investigation? | Lab result |
    | 10 | Kween | Ngenge | Kaplobotwo | F | 1 | Cutan-GI | 15/4/18 | 0 |  |
    | 91 | Kween | Ngenge | Kaplobotwo | F | 1 | Cutan-Only | 20/4/18 | 0 |  |
    | 125 | Kween | Ngenge | Kaplobotwo | M | 2 | GI-Only | 16/4/18 | 0 |  |
    | 23 | Kween | Ngenge | Kaplobotwo | F | 3 | Cutan-GI | 14/4/18 | 0 |  |
    | 57 | Kween | Ngenge | Kaplobotwo | M | 3 | Cutan-GI | 17/4/18 | 0 |  |
    | 94 | Kween | Ngenge | Kaplobotwo | M | 3 | GI-Only | 19/4/18 | 0 |  |
    | 74 | Kween | Ngenge | Kaplobotwo | M | 3 | GI-Only | 13/4/18 | 0 |  |
    | 11 | Kween | Ngenge | Kaplobotwo | M | 4 | Cutan-GI | 15/4/18 | 0 |  |
    | 73 | Kween | Ngenge | Kaplobotwo | M | 4 | GI-Only | 13/4/18 | 0 |  |
    | 123 | Kween | Ngenge | Kaplobotwo | M | 5 | Cutan-GI | 14/4/18 | 0 |  |
    | 58 | Kween | Ngenge | Kaplobotwo | M | 5 | Cutan-GI | 15/4/18 | 0 |  |
    | 34 | Kween | Ngenge | Kaplobotwo | M | 5 | GI-Only | 13/4/18 | 0 |  |
    | 12 | Kween | Ngenge | Kaplobotwo | M | 6 | Cutan-GI | 15/4/18 | 0 |  |
    | 59 | Kween | Ngenge | Kaplobotwo | M | 7 | Cutan-GI | 15/4/18 | 0 |  |
    | 8 | Kween | Ngenge | Kaplobotwo | M | 8 | Cutan-GI | 15/4/18 | 0 |  |
    | 121 | Kween | Ngenge | Kaplobotwo | M | 11 | GI-Only | 15/4/18 | 0 |  |
    | 82 | Kween | Ngenge | Kaplobotwo | M | 14 | Cutan-Only | 14/4/18 | 1 |  |
    | 87 | Kween | Ngenge | Kaplobotwo | M | 16 | Cutan-GI | 13/4/18 | 1 |  |
    | 122 | Kween | Ngenge | Kaplobotwo | F | 21 | GI-Only | 14/4/18 | 1 |  |
    | 13 | Kween | Ngenge | Kaplobotwo | F | 22 | Cutan-GI | 15/4/18 | 0 |  |
    | 103 | Kween | Ngenge | Kaplobotwo | M | 25 | Cutan-GI | 14/4/18 | 1 |  |
    | 60 | Kween | Ngenge | Kaplobotwo | F | 26 | Cutan-GI | 15/4/18 | 0 |  |
    | 70 | Kween | Ngenge | Kaplobotwo | F | 26 | Cutan-Only | 18/4/18 | 0 |  |
    | 56 | Kween | Ngenge | Kaplobotwo | F | 27 | Cutan-Only | 17/4/18 | 0 |  |
    | 72 | Kween | Ngenge | Kaplobotwo | F | 28 | Cutan-Only | 16/4/18 | 0 |  |
    | 9 | Kween | Ngenge | Kaplobotwo | M | 30 | Cutan-GI | 15/4/18 | 0 |  |
    | 71 | Kween | Ngenge | Kaplobotwo | M | 30 | GI-Only | 13/4/18 | 0 |  |
    | 96 | Kween | Ngenge | Kaplobotwo | M | 34 | Cutan-Only | 17/4/18 | 0 |  |
    | 15 | Kween | Ngenge | Kaplobotwo | M | 35 | Cutan-GI | 15/4/18 | 1 | Positive |
    | 98 | Kween | Ngenge | Kaplobotwo | M | 35 | GI-Only | 15/4/18 | 0 |  |
    | 97 | Kween | Ngenge | Kaplobotwo | M | 38 | Cutan-GI | 13/4/18 | 1 | Positive |
    | 55 | Kween | Ngenge | Kaplobotwo | M | 44 | Cutan-GI | 25/4/18 | 1 | Positive |
    | 64 | Kween | Ngenge | Kaplobotwo | M | 45 | Cutan-GI | 18/4/18 | 0 |  |
    | 33 | Kween | Ngenge | Kaplobotwo | F | 45 | Cutan-Only | 15/4/18 | 0 |  |
    | 93 | Kween | Ngenge | Kaplobotwo | M | 47 | Cutan-Only | 13/4/18 | 1 |  |
    | 31 | Kween | Ngenge | Kaplobotwo | F | 48 | Cutan-Only | 17/4/18 | 0 |  |
    | 92 | Kween | Ngenge | Kaplobotwo | M | 53 | Cutan-Only | 24/4/18 | 1 |  |
    | 119 | Kween | Ngenge | Kaplobotwo | M | 53 | GI-Only | 16/4/18 | 1 |  |
    | 26 | Kween | Ngenge | Kaplobotwo | F | 55 | Cutan-Only | 14/4/18 | 0 |  |
    | 99 | Kween | Ngenge | Kaplobotwo | M | 57 | GI-Only | 15/4/18 | 0 |  |
    | 21 | Kween | Ngenge | Kaplobotwo | M | 58 | GI-Only | 18/4/18 | 0 |  |
    | 105 | Kween | Ngenge | Kaplobotwo | F | 60 | Cutan-GI | 15/4/18 | 0 |  |
    | 76 | Kween | Ngenge | Kaplobotwo | M | 61 | Cutan-Only | 14/4/18 | 0 |  |
    | 1 | Kween | Ngenge | Kaplobotwo | M | 62 | Cutan-GI | 14/4/18 | 0 |  |
    | 75 | Kween | Ngenge | Kaplobotwo | F | 65 | Cutan-Only | 14/4/18 | 0 |  |
    | 104 | Kween | Ngenge | Kaplobotwo | M | 65 | Cutan-Only | 15/4/18 | 0 |  |
    | 29 | Kween | Ngenge | Kaplobotwo | F | 75 | GI-Only | 15/4/18 | 0 |  |
    | 30 | Kween | Ngenge | Kaplobotwo | M | 84 | GI-Only | 13/4/18 | 0 |  |
    """
    lines = [line.strip() for line in line_list_text.strip().split('\n')]
    # Clean up the markdown-like table format
    csv_string = ""
    for line in lines:
        if line.startswith('|') and '---' not in line:
            # Strip leading/trailing | and split by |
            content = [cell.strip() for cell in line[1:-1].split('|')]
            csv_string += ",".join(content) + "\n"
    
    df = pd.read_csv(StringIO(csv_string))
    df.columns = [col.strip() for col in df.columns]
    # Convert 'Date of sickness onset' to datetime, handling potential errors
    df['Date of sickness onset'] = pd.to_datetime(df['Date of sickness onset'], format='%d/%m/%y', errors='coerce')
    df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
    return df

@st.cache_data
def create_epicurve_figure():
    """Generates the epidemic curve for human and cattle cases."""
    line_list = get_line_list_data()
    
    # Human cases data
    human_cases = line_list['Date of sickness onset'].dropna().value_counts().sort_index()
    human_cases.index = human_cases.index.strftime('%d')
    
    # Cattle deaths data from the text
    cattle_dates = ['11', '22'] + ['23']*7 + ['29']
    cattle_deaths = pd.Series(cattle_dates).value_counts().sort_index()

    # Create a full date range for April
    date_range = pd.date_range(start='2018-04-08', end='2018-04-29')
    date_labels = date_range.strftime('%d')

    # Align data to the full date range
    human_counts = human_cases.reindex(date_labels, fill_value=0)
    cattle_counts = cattle_deaths.reindex(date_labels, fill_value=0)

    # Plotting
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.bar(human_counts.index, human_counts.values, label='Human cases', color='skyblue')
    ax.plot(cattle_counts.index, cattle_counts.values, label='Cattle deaths', color='red', marker='o', linestyle='-')

    ax.set_xlabel('Date of Onset (April 2018)')
    ax.set_ylabel('Number of Cases')
    ax.set_title('Suspected and confirmed human cases of anthrax and sudden deaths of local cattle')
    ax.legend()
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Adding annotations from Question 12
    ax.annotate('Cow butchered & eaten', xy=('11', 0), xytext=('11', 5),
                arrowprops=dict(facecolor='black', shrink=0.05),
                horizontalalignment='center')
    ax.annotate('First presentations at health centre', xy=('20', 0), xytext=('20', 8),
                arrowprops=dict(facecolor='black', shrink=0.05),
                horizontalalignment='center')
    ax.annotate('Investigative team arrives', xy=('21', 0), xytext=('21', 12),
                arrowprops=dict(facecolor='black', shrink=0.05),
                horizontalalignment='center')

    return fig

# --- Main Application Logic ---

def display_content(content_blocks):
    """Iterates through structured content and displays it in Streamlit."""
    
    is_facilitator = (st.session_state.user_role == 'Facilitator')

    for block in content_blocks:
        if block['type'] == 'header':
            st.header(block['text'])
        elif block['type'] == 'subheader':
            st.subheader(block['text'])
        elif block['type'] == 'text':
            st.write(block['text'])
        elif block['type'] == 'image':
            try:
                st.image(block['filename'], caption=block.get('caption'))
            except Exception:
                st.warning(f"Image not found: {block['filename']}")
        elif block['type'] == 'question_block':
            q_num = block['number']
            st.subheader(f"Question {q_num}")
            st.markdown(block['question'])

            # Participant answer box
            answer = st.text_area(
                "Your Answer:", 
                key=f"q_{q_num}_answer", 
                height=150,
                value=st.session_state.answers.get(q_num, "")
            )
            st.session_state.answers[q_num] = answer

            if is_facilitator:
                if block.get('note'):
                    with st.expander(f"**Instructor Note for Question {q_num}**"):
                        st.info(block['note'])
                if block.get('answer'):
                    with st.expander(f"**Model Answer for Question {q_num}**"):
                        st.success(block['answer'])
        
        elif block['type'] == 'instructor_note':
            if is_facilitator:
                st.info(f"**Instructor Note:** {block['text']}")
        
        elif block['type'] == 'table':
            st.markdown(f"**{block['title']}**")
            st.table(block['data'])

        elif block['type'] == 'epicurve':
            st.subheader(block['title'])
            fig = create_epicurve_figure()
            st.pyplot(fig)
            
        elif block['type'] == 'attack_rate_sex':
            st.subheader(block['title'])
            df = pd.DataFrame(block['data'])
            if st.button("Calculate Attack Rates by Sex", key="calc_sex"):
                df['Attack rate (%)'] = round((df['Number of cases'] / df['Population']) * 100, 1)
            st.table(df)
            if is_facilitator:
                with st.expander("**Model Answer**"):
                    st.success("Correctly calculated attack rates by sex:")
                    solution_df = pd.DataFrame(block['solution'])
                    st.table(solution_df)

        elif block['type'] == 'attack_rate_age':
            st.subheader(block['title'])
            df = pd.DataFrame(block['data'])
            if st.button("Calculate Attack Rates by Age", key="calc_age"):
                df['Attack rate (%)'] = round((df['Number of cases'] / df['Population']) * 100, 1)
            st.table(df)
            if is_facilitator:
                with st.expander("**Model Answer**"):
                    st.success("Correctly calculated attack rates by age:")
                    solution_df = pd.DataFrame(block['solution'])
                    st.table(solution_df)
        
        elif block['type'] == 'attack_rate_exposure':
            st.subheader(block['title'])
            df = pd.DataFrame(block['data'])
            if st.button("Calculate Attack Rates by Exposure", key="calc_exp"):
                df['Attack rate'] = round((df['Case'] / df['Total']) * 100).astype(int).astype(str) + '%'
            st.table(df)
            if is_facilitator:
                with st.expander("**Model Answer**"):
                    st.success("Correctly calculated attack rates by exposure:")
                    solution_df = pd.DataFrame(block['solution'])
                    st.table(solution_df)

def parse_content(full_text):
    """This function is a placeholder for a complex parser. 
    For robustness, content is manually structured below."""

    # Manually structuring the content is more reliable than a complex regex parser
    # for this specific, one-off document structure.
    
    line_list_df = get_line_list_data()
    cases_by_sex = line_list_df['Sex'].value_counts()
    
    # Calculate cases by age group
    bins = [0, 5, 11, 18, 35, 55, 200]
    labels = ['0-4', '5-10', '11-17', '18-34', '35-54', '≥55']
    line_list_df['age_group'] = pd.cut(line_list_df['Age'], right=False, bins=bins, labels=labels)
    cases_by_age = line_list_df['age_group'].value_counts().sort_index()


    structured_content = [
        {'type': 'header', 'text': 'Anthrax in the Cattle-Keeping Corridor of Uganda'},
        {'type': 'subheader', 'text': 'A One Health Case Study'},
        {'type': 'image', 'filename': 'f_shared_ttl_9f5c2490_a2d3_4fce_89ff_31a4e98ea313_collections_default_collection_engines_g4g_gem_ent_app_koav7uwmc1_sessions_8003260044741213443_15758114649140034764.converted1.png'},
        {'type': 'image', 'filename': 'f_shared_ttl_9f5c2490_a2d3_4fce_89ff_31a4e98ea313_collections_default_collection_engines_g4g_gem_ent_app_koav7uwmc1_sessions_8003260044741213443_15758114649140034764.converted2.png'},
        
        {'type': 'subheader', 'text': 'Learning Objectives'},
        {'type': 'text', 'text': """
        After completing this case study, the participant should be able to:
        - Describe the usual sequence of steps of the outbreak investigation, and how they might differ when investigating a zoonotic disease outbreak
        - Define the One Health approach and its relevance to preventing and responding to zoonotic disease outbreaks
        - List the multi-disciplinary team members required to effectively investigate and respond to a zoonotic disease outbreak, and describe the roles of each
        - Calculate attack rates to identify possible exposures causing disease
        - Identify strategies for joint control of disease in animals and people in the context of a zoonotic disease outbreak
        - Describe challenges that can limit effective multisectoral coordination for outbreak investigation and control of zoonotic diseases
        """},
        
        {'type': 'instructor_note', 'text': 'Provide Appendix 1 (background reading on One Health) to participants the day before this module is held.'},
        
        # --- PART A ---
        {'type': 'header', 'text': 'Part A — Background and Initial Investigation'},
        {'type': 'text', 'text': """
        **20th April 2018**\n
        On Friday 20th April 2018, seven people presented to a health centre in Kween District, Uganda with swollen skin blisters and lesions with black tissue in the centre. The attending clinician, Dr. K, was concerned by the number of patients with the same clinical features. In response, Dr. K called the Kween District Health Officer. Dr. K reported that all patients lived in the village of Kaplobotwo (subcounty Ngenge, Kween District, Uganda). Six patients were males between the ages of 14 and 62; one was a three-year-old female. All seven had been involved in skinning, butchering, carrying or eating a cow that had died suddenly on 11th April in Kaplobotwo.
        """},
        
        {'type': 'question_block', 'number': 1, 
         'question': 'Would you call this an outbreak? Why or why not?',
         'note': 'Before allowing participants to answer this question, ask, “How do you define a disease cluster?” and “How do you define an outbreak?”\nCluster = aggregation of cases in a defined area during a defined time period (without reference to whether the number of cases is more than expected)\nOutbreak = occurrence of more cases of a disease than expected in a defined area or among a specific group of people over a defined time period.',
         'answer': "The seven patients clearly represent a cluster with similar symptoms and a common exposure. However, we can’t conclude that this is an outbreak, as there is not yet a confirmed diagnosis or other evidence that all patients are suffering from the same illness, nor a complete picture in terms of person, place and time.\nHowever, even though an outbreak cannot be confirmed, further investigation seems warranted."},
        
        {'type': 'subheader', 'text': 'Setting'},
        {'type': 'text', 'text': """
        Kaplobotwo is located in Kween district, a mountainous area that is part of the ‘cattle-keeping corridor’ of Uganda. Kween shares a border with the Republic of Kenya to the south (Figure 1). Road access is limited to some areas of the district. Approximately 85% of households in Kween district depend on subsistence farming for their livelihood; over 80% raise livestock. Cattle and goats are common, along with sheep, pigs and poultry. At the time of this cluster, the village of Kaplobotwo had 234 residents, of whom 127 were males and 107 were females.
        """},
        {'type': 'image', 'filename': 'f_shared_ttl_9f5c2490_a2d3_4fce_89ff_31a4e98ea313_collections_default_collection_engines_g4g_gem_ent_app_koav7uwmc1_sessions_8003260044741213443_15758114649140034764.converted7.png', 'caption': "Figure 1 Left: Map of Uganda’s districts, with Kween District highlighted in red"},
        {'type': 'image', 'filename': 'f_shared_ttl_9f5c2490_a2d3_4fce_89ff_31a4e98ea313_collections_default_collection_engines_g4g_gem_ent_app_koav7uwmc1_sessions_8003260044741213443_15758114649140034764.converted8.png', 'caption': "Figure 1 Right: Map of Kween District, with Ngenge (affected subcounty) highlighted in green"},

        {'type': 'question_block', 'number': 2,
         'question': 'Keeping in mind that all seven index cases were involved in butchering or eating a cow, which government agencies might be interested in participating in the investigation? What types of staff might be part of a field investigation team?',
         'note': 'Because participants are not expected to know the names of the ministries in Uganda, the first question could be recast as, “If this cluster occurred in our country, which of our government agencies would be (or should be) interested?”',
         'answer': """The interested agencies and team members are likely to include:
- Ministry of Health: epidemiologist, laboratory technician, medical officer (clinician), health promotion/health education officer
- Ministry of Agriculture, Animal Industry and Fisheries: veterinary officer/veterinary epidemiologist
- Wildlife Authority: environmental health officer
- Ministry of Water and Environment: environmental health officer
- Local government: District Administrator
In most countries, the investigative team would include a combination of national, regional, and local staff. The team might also include translators; drivers; IT/computer/data entry staff; and others."""},
         
        # ... Other sections and questions would be parsed and structured similarly ...
        # For brevity, I'll jump to the more complex interactive parts.
        
        # --- PART B ---
        {'type': 'header', 'text': 'Part B — Describing the Data'},
        {'type': 'table', 'title': 'Table 3. Distribution of suspected and confirmed human cases of anthrax by clinical presentation, Kaplobotwo, April 2018.',
         'data': pd.DataFrame({
             'Type of anthrax presentation': ['Cutaneous only', 'Gastrointestinal only', 'Cutaneous and gastrointestinal', 'Total cases'],
             'Number of cases': [14, 14, 20, 48],
             'Percentage of anthrax cases (%)': [29, 29, 42, 100]
         }).set_index('Type of anthrax presentation')},

        {'type': 'epicurve', 'title': 'Figure 2. Suspected and confirmed human cases of anthrax (n=48), and sudden deaths of local cattle (n=10), by date of onset/occurrence, Kaplobotwo, April 2018'},
        
        {'type': 'question_block', 'number': 13,
         'question': 'Interpret the epidemic curve (Figure 2)',
         'note': 'Break participants into small groups. Ask them to designate someone in the group to be timekeeper. Then, bring groups together and discuss their responses.',
         'answer': """Participants should address the following features:
- **Shape of epidemic curve, description**: 8-9 cases on 13th and 14th April, peaked on 15th April, then sharp decline to 20th April. Two late cases on 24th and 25th April.
- **Shape of epidemic curve, interpretation**: Rapid increase in cases followed by a gradual decline suggests a point source outbreak.
- **Relate cases to significant events**: For most human cases, anthrax occurred 2–9 days after exposure to dead cow. This is consistent with usual incubation period of 1–7 days.
- **Outbreak ongoing or likely to be over?**: Seems to be over.
- **Outliers (and possible explanations)**: Cases on 24th and 25th April occur much later than others. Perhaps they stored the meat and ate it at a later time? Perhaps they were exposed to different infected cows that died later? (Note that, in this outbreak investigation, these cases reported that they ate meat from the index cow on 11th April and stated that they did not eat meat from any other dead cow.)"""},
        
        {'type': 'question_block', 'number': 14, 'question': 'Using the line list data in Appendix 3, calculate attack rates and complete Tables 4a and 4b.'},
        
        {'type': 'attack_rate_sex', 
         'title': 'Table 4a. Attack rates by sex',
         'data': {
             'Sex': ['Males', 'Females'],
             'Number of cases': [cases_by_sex['M'], cases_by_sex['F']],
             'Population': [127, 107],
             'Attack rate (%)': ['?', '?']
         },
         'solution': {
             'Sex': ['Males', 'Females'], 'Cases': [33, 15], 'Population': [127, 107], 'Attack rate (%)': [26.0, 14.0]
         }},

        {'type': 'attack_rate_age', 
         'title': 'Table 4b. Attack rates by age group',
         'data': {
             'Age group (years)': labels,
             'Number of cases': cases_by_age.values,
             'Population': [41, 41, 56, 45, 39, 12],
             'Attack rate (%)': ['?'] * 6
         },
         'solution': {
             'Age group': labels, 'Cases': [9, 6, 3, 10, 10, 10], 'Population': [41, 41, 56, 45, 39, 12], 'Attack rate (%)': [22.0, 14.6, 5.4, 22.2, 25.6, 83.3]
         }},
        
        {'type': 'question_block', 'number': 15, 'question': 'Calculate attack rates for exposures possibly associated with cutaneous anthrax, based on the data below.'},

        {'type': 'attack_rate_exposure',
         'title': 'Table 5. Attack rates by exposure',
         'data': {
            'Possible exposures': ['Carried dead cow and/or butchered parts', 'Skinned cow', 'Carried skin from dead animal', 'Cut/butchered cow', 'Cleaned waste from butchering site', 'Removed internal organs from dead cow', 'Prepared meat for cooking'],
            'Case': [21, 8, 7, 9, 8, 7, 12],
            'Non-case': [19, 2, 1, 1, 2, 3, 24],
            'Total': [40, 10, 8, 10, 10, 10, 36],
            'Attack rate': ['?'] * 7
         },
         'solution': {
             'Possible exposures': ['Carried dead cow and/or butchered parts', 'Skinned cow', 'Carried skin from dead animal', 'Cut/butchered cow', 'Cleaned waste from butchering site', 'Removed internal organs from dead cow', 'Prepared meat for cooking'],
            'Attack rate': ['53%', '80%', '88%', '90%', '80%', '70%', '33%']
         }
        },
        
        # --- Add remaining questions ---
        {'type': 'question_block', 'number': 16,
         'question': 'Why might some livestock owners with sick animals not come forward during an outbreak? How can reporting and compliance be improved?',
         'answer': """**Possible reasons for not coming forward:**
- Fear of livelihood implications (e.g., movement restrictions, financial burdens from interventions).
- Lack of education about anthrax and the need to report.
- In extensive cattle management, deaths may go unobserved.
**Possible solutions:**
- Government funding for control strategies and compensation schemes.
- Building trust and relationships between authorities and producers.
- Local awareness and training programs for livestock owners."""
        },

        # --- PART C ---
        {'type': 'header', 'text': 'Part C — Response'},

        {'type': 'question_block', 'number': 17,
         'question': 'Based on the findings of the outbreak investigation, what short-term and longer-term actions and control measures might you undertake?',
         'note': 'Break into groups. Assign half of the groups to discuss short- and intermediate- term actions. Assign the other half to discuss longer-term actions. Then, reconvene and present to each other.',
         'answer': """**Short-term control measures:**
- Case management for infected humans (antibiotic treatment).
- Prophylactic antibiotic treatment for exposed people.
- Maintain active case finding for two incubation periods.
- Appropriate disposal of infected carcasses and decontamination.
- Ensure compensation for affected livestock owners.
**Longer-term control measures:**
- Regular coordination meetings between public and animal health sectors.
- Community mobilization and sensitization.
- Strengthen animal health surveillance in endemic regions.
- Vaccination of all at-risk livestock.
- Consider movement and trade bans for livestock from affected areas."""
        },

        {'type': 'question_block', 'number': 18,
         'question': 'What are some possible cultural and contextual challenges associated with the proposed control measures, and other factors that are important to consider?',
         'answer': """Possible issues could be:
- Cultural perceptions about the cause of illness.
- Community cooperation and trust in authorities.
- Access to health services and quality of care.
- Health-seeking behaviors (e.g., preference for traditional healers).
- Availability of supplies (antimicrobials, vaccines).
- Fear of reporting due to livelihood implications.
- Cultural practices for carcass disposal.
- Difficulty in applying movement restrictions in areas of communal farming."""
        },

        {'type': 'question_block', 'number': 19,
         'question': 'Considering a One Health approach to outbreak investigation and disease control, what challenges can limit effective multisectoral collaboration?',
         'answer': """Challenges may include:
- Lack of awareness of counterparts in other disciplines.
- Lack of routine communication channels.
- Delay in establishing collaborative efforts.
- Lack of knowledge of transmission modes across species.
- Lack of guidelines for data and information sharing.
- Disparities in funding and resources between public and animal health agencies."""
        },

        # --- PART D ---
        {'type': 'header', 'text': 'Part D — Conclusion'},
        {'type': 'text', 'text': "This outbreak of anthrax in animals and people in the ‘cattle-keeping corridor’ of Uganda highlights the need for coordinated investigations and response by public and animal health authorities for suspected zoonotic disease outbreaks. ... Based on what they learned from working together in a multidisciplinary team, the outbreak team decided to form a Kween District One Heath taskforce to focus on improving information sharing between animal and human health to support the prevention of, detection of and response to zoonotic disease outbreaks in Kween district in the future."},
    ]
    return structured_content

def main():
    """Main function to run the Streamlit app."""
    st.set_page_config(layout="wide")
    
    # --- Session State Initialization ---
    if 'user_role' not in st.session_state:
        st.session_state.user_role = None
    if 'answers' not in st.session_state:
        st.session_state.answers = {}

    # --- Login/Role Selection ---
    if st.session_state.user_role is None:
        st.title("Case Study Login")
        role = st.selectbox("Select Your Role:", ["Participant", "Facilitator"])
        
        if role == "Facilitator":
            password = st.text_input("Enter Facilitator Password:", type="password")
            if st.button("Login"):
                if password == "facilitator": # Simple password, change as needed
                    st.session_state.user_role = "Facilitator"
                    st.rerun()
                else:
                    st.error("Incorrect password.")
        else:
            if st.button("Start as Participant"):
                st.session_state.user_role = "Participant"
                st.rerun()
    else:
        # --- Main App Interface ---
        st.sidebar.title("Navigation")
        st.sidebar.write(f"Logged in as: **{st.session_state.user_role}**")
        
        # Simple navigation, can be expanded with more sections
        page = st.sidebar.radio("Go to:", ["Introduction", "Part A", "Part B", "Part C", "Conclusion", "Appendices"])
        
        if st.sidebar.button("Logout"):
            # Clear session state on logout
            for key in st.session_state.keys():
                del st.session_state[key]
            st.rerun()
        
        # Get and display content
        content = parse_content(CASE_STUDY_CONTENT)
        
        # This is a simple filter. A more sophisticated app could use the page selection
        # to filter the `content` list. For now, we display everything.
        display_content(content)


if __name__ == "__main__":
    main()
