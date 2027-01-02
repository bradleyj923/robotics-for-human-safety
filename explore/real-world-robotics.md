# Seven examples that turn curiosity into engineering

Start with the human need. Then ask what the machine, the operator and the rest of the response system must do together.

## 1. Bring an AED before the ambulance

**If a drone can deliver dinner, could it deliver a chance to survive?** Imagine a cardiac arrest three blocks from a school. An automated external defibrillator (AED) is nearby, but inside a building. What if a 911 call could launch a dedicated AED drone while the dispatcher guides CPR and the ambulance is already on its way?

### Why this is personal for Brad

As a volunteer firefighter in suburban Minneapolis, Brad gave CPR to dozens of people, usually while waiting for paramedics and their defibrillator. He did the chest compressions and the assisted breathing. Not one of those patients survived.

That was not for want of effort or speed. In a cardiac arrest the heart's rhythm has usually failed, which is an electrical problem. CPR is mechanical: it keeps blood moving and cannot restore a rhythm. In those years only the paramedics carried a defibrillator, and the ambulance could be three minutes away or fifteen.

He has held dozens of people in his arms as they took their final breaths. He lost his father to heart disease when he was 21, and his brother to cardiac arrest last year. The minutes before a defibrillator arrives are not numbers on a chart to him, and they are why faster AED delivery matters.

**CPR and defibrillation work together.** CPR helps keep blood flowing to the brain and heart. An AED analyzes the rhythm and advises or delivers a shock when appropriate; not every cardiac arrest has a shockable rhythm. Faster access matters, but it complements CPR and emergency medical care rather than replacing them. Follow 911 dispatcher and AED instructions, and do not interrupt CPR to go searching for a device when someone else can retrieve it.

**The stakes behind the idea.** Not everyone gets a second chance. The AHA's 2025 guidelines report that only 10.5% of adults in the 2024 CARES out-of-hospital cardiac-arrest data survived to hospital discharge, roughly one in ten. That is a registry-wide outcome across participating systems, not an estimate for a particular person or a statistic about surviving a first heart attack. It is a reason to strengthen every link in the response, not to give up. [AHA 2025 guidelines: survival data](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-basic-life-support/)

A heart attack blocks blood flow to heart muscle; cardiac arrest means the heart is no longer pumping blood effectively around the body. A heart attack can cause cardiac arrest, but they are not interchangeable. [AHA: cardiac arrest versus heart attack](https://cpr.heart.org/en/resources/cardiac-arrest-vs-heart-attack)

**What a minute can mean:** The American Heart Association's 2025 guidelines cite a registry study of witnessed out-of-hospital arrests with an initial rhythm of ventricular fibrillation. Each additional minute to the first shock was associated with a **6% lower probability of survival to hospital discharge**. This is an observed relationship in that group, not six percentage points subtracted from every patient's chances each minute. [AHA 2025 guidelines, section 9.2](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-basic-life-support/)

### This part is already being tested

**Sweden:** In a study published in 2023, drones delivered AEDs before ambulances in 37 of the 55 cases with comparable arrival times, gaining a median 3 minutes and 14 seconds in those earlier deliveries. Of the 37 earlier deliveries, 18 were confirmed out-of-hospital cardiac arrests treated by EMS, and the delivered AED was attached before EMS arrival in six of those 18. The important next step is not merely getting equipment to the address, but getting it into use.

**United States:** Duke Health reported in November 2025 that a clinical trial in Clemmons, North Carolina, was dispatching AED drones during real 911 calls, alongside EMS. A dispatcher coordinates with a drone pilot, the aircraft lowers the AED by winch, and the dispatcher guides a bystander in retrieving and using it. That is remarkably close to Brad's starting question, not a scenario that must wait until 2050.

**Your move:** Earlier delivery is only one measure of success. Of 18 confirmed, EMS-treated cardiac arrests with earlier drone delivery, the delivered AED was attached before EMS arrival in six. What could make the handoff safer, clearer or faster for a bystander? Design the first sixty seconds after the AED lands for a frightened person who has never seen one.

### The next design challenge: a neighborhood response network

Brad's idea is to think beyond one aircraft: could schools, fire stations, police stations, pharmacies or rural community hubs host a network that brings AEDs to nearby homes and public places? Treat these as possible sites to evaluate, not instructions to remove the only AED a school needs.

- **Place it where minutes matter.** Map travel times, cardiac-arrest locations and communities poorly served by existing response.
- **Make it ready when the building is closed.** Consider dedicated outdoor equipment, batteries, maintenance and safe delivery in wind, rain and darkness.
- **Keep the whole response working.** Coordinate dispatch and flight permissions, retain on-site AED coverage, and design a handoff that does not pull the only rescuer away from CPR.
- **Measure useful help, not impressive flight.** How much sooner are the pads attached? Can a frightened bystander find and use the equipment?

### From equipment on a wall to a resource on a network

Brad's analogy is the parked car: what if an asset waiting in one place could serve someone who needs it elsewhere? Applied to emergency equipment, the goal is not to keep every AED busy. A device waiting for an emergency is doing its job. The opportunity is to connect that readiness to a larger neighborhood without leaving its home site unprotected.

**A building block already exists.** PulsePoint's National Emergency AED + Resource (NEAR) Registry connects resource locations with emergency communication centers and records access information. In participating communities, AED-needed alerts ask subscribed people to bring a registered device to a nearby emergency. These alerts use the AED's location, not the subscriber's personal location. That is a useful companion to the location-aware responder concept that inspired Brad, but it is not an automatic drone-launch service.

**The question worth building around.** Could a 911 system match a confirmed incident location with the fastest appropriate, ready resource, then coordinate a person or an authorized drone delivery? Convenience delivery asks how quickly a package can reach your door. Here the question is how quickly the nearest available, suitable drone and AED can bring usable help to a person in cardiac arrest, when minutes can mean the difference between life and death. The nearest pin on a map may not be the fastest usable AED. The system would need to know whether the cabinet is accessible, the device and aircraft are ready, the route is safe, and someone can receive the package. A dispatcher-supervised network could automate the matching while keeping emergency judgment and fallback arrangements clear.

- **Technical readiness.** Design trustworthy status updates, secure dispatch commands, accurate delivery locations and a safe response to lost communications. Test the full chain from call to usable equipment, including failures, not just successful flights.
- **Access and operating responsibility.** Who can release the equipment, who receives it, and who replaces used pads or restores the kit afterward? Plan for locked buildings, nighttime access, languages, disability access and overlapping emergencies. A dedicated community delivery AED may be better than borrowing a school's only unit.
- **Policy and sustained funding.** Agree on ownership, medical oversight, aviation approvals, privacy, liability, staffing and maintenance before launch. Include communities with few resources, not only neighborhoods that can afford the hardware.

The same design question could extend to bleeding-control kits or other first-aid supplies. NEAR already lists bleeding-control kits, epinephrine and naloxone alongside AEDs; that does not establish that any particular item is approved for drone delivery or appropriate for every caller. Each proposed payload needs its own clinical purpose, storage requirements, trained support and delivery plan. The student challenge: choose one community, one emergency need and one measurable improvement, then build a small simulation before proposing a fleet.

- [PulsePoint: NEAR emergency-resource registry](https://www.pulsepoint.org/near-registry)
  - Explore the existing information infrastructure for finding equipment, understanding access and notifying people. Ask what an authorized delivery layer would need to add.
- [PulsePoint: 911-initiated AED-needed alerts](https://www.pulsepoint.org/aed-needed-alerts)
  - See how responsible parties and approved subscribers can already help move a nearby AED toward an emergency.

A further question is whether a future mobile robot could assist when no capable bystander is present. That adds harder tasks: reaching the patient, gaining access to the chest, placing pads and supporting safe clinical decisions. The studies linked here use human bystanders, not autonomous robotic treatment. For a young engineer, the invitation is to choose one missing step and ask how it could become safer, simpler or faster.

**Explore the evidence**

- [Swedish AED drone study](https://pubmed.ncbi.nlm.nih.gov/38000871/)
  - A real-world study linking delivery times to bystander use. Look at the gap between arriving first and actually helping.
- [Duke's 911 drone trial](https://corporate.dukehealth.org/news/drones-now-deliver-aeds-during-real-911-calls-first-its-kind-us-study)
  - See how researchers and public-safety teams connect dispatchers, pilots, drones and people on the ground.
- [American Heart Association: AEDs and CPR](https://www.heart.org/en/news/2023/01/17/5-things-)
  - Understand why CPR and timely defibrillation belong in the same response, and how an AED guides its user.

## 2. Put a machine in the risky position
**Evidence: deployed firefighting equipment.** The Los Angeles Fire Department introduced the remotely operated Thermite RS3 to deliver water while keeping an operator farther from a hazardous position. It demonstrates that useful robotics does not require complete autonomy. [LAFD introduction and visuals](https://lafd.org/news/lafd-debuts-rs3-first-robotic-firefighting-vehicle-united-states)

**Ask:** Which task needs a person physically present, and which needs human judgment from a safer location?

The RS3 changes where a person needs to stand to apply judgment and useful force. It suggests a practical kind of progress: let the machine bear more exposure while trained responders stay involved in the decision. A remotely operated system can be a major advance without pretending to replace the crew.

## 3. Make an unfamiliar building understandable
**Evidence: development and testing.** Indoor-drone mapping work highlighted by NIST explores how images and maps can help incident commanders. The hard parts include narrow spaces, limited flight time and environments where GPS is unavailable. [NIST's mapping story](https://www.nist.gov/blogs/taking-measure/drones-disaster-zones-how-advanced-3d-mapping-technology-can-help-first)

**Ask:** What does a responder need on a map that a beautiful 3D model might not show?

A map becomes valuable when it reduces uncertainty at the moment a decision must be made. Think beyond impressive imagery to routes, obstacles, confidence and information a responder can actually absorb under pressure.

## 4. Sense the hazard without sending someone toward it
**Evidence: technology development.** NASA-supported Squishy Robotics developed drop-resistant sensor robots for hazardous environments. A device left near a hazard can provide a different view than a drone passing overhead. [NASA story and images](https://www.nasa.gov/technology/tech-transfer-spinoffs/nasa-developed-spherical-robots-to-the-rescue/)

**Ask:** Which measurements would change the decision to approach, evacuate or wait? How would uncertainty be displayed?

Squishy Robotics invites a different mental picture of a robot: not necessarily something that walks, but something that survives arrival and reports from a place people should not yet enter. A small package of trustworthy information can change a large decision about exposure and response.

## 5. Turn readings into an earlier warning
**Evidence: AI research.** NIST researchers have investigated machine-learning models that predict flashover using temperature information. This is an example of interpreting measurements, not simply adding another camera. [NIST research overview](https://www.nist.gov/news-events/news/2022/08/ai-may-come-rescue-future-firefighters)

**Ask:** How early must an alert arrive to be useful? What are the costs of missed warnings and frequent false alarms?

Flashover is a dangerous transition in a compartment fire, when conditions can escalate rapidly. The promise of prediction is time to recognize danger and act, rather than a more detailed account after the event. That makes the quality and timing of a warning as important as the intelligence of the model.

## 6. Find casualties, then help medics sort who needs help first

**Evidence: competition test with simulated casualties.** In November 2026, the University of Maryland team RoboScout won the Systems competition at the DARPA Triage Challenge finals at Disaster City in College Station, Texas, and the $1.5 million grand prize. RoboScout paired custom drones with three Boston Dynamics Spot robot dogs, Apollo, Balto and Cairo, to locate simulated casualties, assess their injuries, and help human medics decide who to treat first.

**What the test showed, and what it did not.** Reporting on the finals says RoboScout and its medics found every casualty placed on the course, while medics working alone found about half. That is a simulated disaster with trained role players, not a real mass-casualty event, and the robots were not hands-off: operators used manual control for nearly 40 percent of each run. The result supports a narrower claim: a mixed team of drones, ground robots and medics can search a dangerous area more completely than medics alone, while people still make the medical decisions.

**Ask:** When robots can find more people than medics can treat at once, how should the system show uncertainty, revisit people whose condition may be worsening, and keep a human accountable for the order of care?

- [DARPA: Triage Challenge finals winners](https://www.darpa.mil/news/2026/triage-finals-winners)
  - The organizer's result: finals concluded November 13, 2026 at Disaster City, with RoboScout winning the Systems competition and $1.5 million.
- [University of Maryland RoboScout: news](https://roboscout.umd.edu/news-2/)
  - The team's own coverage list, including the drones and three Spot robot dogs used to find and assess disaster victims.

## 7. Send the machine on the trip no one should make

**Evidence: real deployment, remotely piloted.** On Christmas Eve, December 24, 2026, Ukrainian soldiers used two remotely piloted ground robots, each about the size of a golf cart, to evacuate four civilians from a front-line village in the Kharkiv region. One robot carried the people, including 88-year-old Nina Posunko. The other carried their belongings. The robots travelled about 20 kilometers into an area where drones watch for anything that moves, guided from a command post, with a speaker on the robot so soldiers could talk the evacuees through boarding. An Associated Press team watched the mission from start to finish and met the four people when they arrived.

**What this showed, and what it did not.** This was not a demonstration. It was a planned operation that took three days to prepare and used a holiday lull in the fighting. The robots were remotely piloted, not autonomous, and the connection dropped and returned during the trip. Hundreds of evacuation requests from front-line areas are still pending, so one successful mission is not a solved problem. It does show the core idea of this collection in its starkest form: when a trip is too dangerous for a person, send a machine, and keep people in charge of the decisions.

**Ask:** What has to keep working when the video freezes, the road is blocked, or the person waiting cannot climb aboard without help? How does the system prove to frightened people that it is safe to trust?

- [Associated Press: Ukrainian soldiers use ground robot to evacuate 4 civilians from a front-line village](https://www.tricityrecordnm.com/articles/associated-press-new-mexico/ukrainian-soldiers-use-ground-robot-to-evacuate-4-civilians-from-a-front-line-village/)
  - AP reporters watched the Christmas Eve evacuation from the command post and met the evacuees on arrival. Supports the date, the four civilians, the roughly 20 kilometer trip, remote piloting, and the three days of planning.

## Also being tested: hear the splash, send the lifebuoy

**Evidence: public demonstration of a system entering field testing.** In Seoul, South Korea, 24 acoustic sensors on the piers of Banpo Bridge listen for splashes, screams and impacts in the Han River. When the system called Pungdeong, Korean for "splash," detects a possible person in the water, AI cross-checks camera footage, alerts rescue teams, and dispatches a drone carrying a lifebuoy. A human operator reviews the video and decides whether to release the lifebuoy, and can hold, cancel or recall the drone. At a public demonstration on December 24, 2026, a dummy was thrown into the river, the sensors heard the splash, the drone dropped a lifebuoy, and a 119 water rescue team recovered the dummy.

**What this showed, and what it did not.** The December 24 event was a controlled demonstration with a mannequin, not a real rescue. The reported figure of 88 percent accuracy in assessing video situations comes from the project team's own November measurements and presentation materials, not independent testing. Regular service at Banpo Bridge is planned to start in February 2027, later than first announced, and to run through 2029, with other Han River bridges considered only after the results are in. The interesting design choice is the division of labor: sensors and AI notice and locate, a drone brings flotation in the first minutes, a person makes the release decision, and human rescuers still do the rescue.

**Ask:** How often will the system cry wolf at splashes that are not people, and who decides how many false alarms are acceptable? What does it do in heavy rain, high wind or darkness, when a fall is hardest to see and hear?

- [Money Today: drone dispatched after detecting splash into water](https://www.mt.co.kr/en/tech/2026/12/24/2026122415292715250)
  - On-the-scene report of the December 24, 2026 demonstration at Banpo Bridge, with the sensor count, the human release decision, and the project team's accuracy figure labeled as theirs.

## Test every idea against the real world

| Dimension | A better question |
|---|---|
| Time | How long from unpacking to useful information or action? |
| Reliability | What happens when a sensor disagrees or a radio link drops? |
| Access | Can it handle stairs, rubble, mud, water or confined spaces? |
| Human use | Can someone operate it with gloves, noise and divided attention? |
| Economics | Can the intended organization afford, maintain and train with it? |
| Value | What measurable risk, delay or burden does it reduce? |

AI may help with perception, planning and interpretation. Remote control may be better for some tasks. Choose the technology after defining success.
