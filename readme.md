# Does AI Human-likeness Affect Students' Memory Performance?

A PsychoPy experiment for Assignment 5 (Written Mini Proposal). It is a
**randomized between-subjects experiment** that tests whether a more
human-like AI voice helps people remember a short lesson on the **Maasai Mara
National Reserve, Kenya**.

Participants hear the same lesson from one of two AI voices, then take a
memory test on what they heard:

- **High human-likeness:** a natural-sounding AI voice
- **Low human-likeness:** a synthetic, monotone (robotic) AI voice

There is **no avatar or other visual manipulation**. In both conditions the
screen shows the same static photo of the Maasai Mara National Reserve
(`images/static_image.jpg`) while the audio plays. The **voice is the only
thing that differs** between the groups.

## Motivation

AI is more and more often presented through virtual tutors that sound like
people. Cross and Ramsey (2021) argue that to understand human-machine
interaction, we need to look at human cognitive processes, at differences in
machine features, and at what users expect and experience. Their framework does
not say whether a more human-like AI voice helps people remember taught
facts. This study tests that question by comparing two AI voices that deliver
exactly the same lesson.

## Research question and hypothesis

> Does a human-like, natural-sounding AI voice help students perform better on
> a memory test than a robotic, monotone AI voice?

- **Hypothesis (H1):** students who learn from the human-like AI voice will
  score higher on the memory test than students who learn from the robotic
  AI voice.
- **Null hypothesis (H0):** voice human-likeness has no effect on memory
  scores.

## Variables

| | |
| --- | --- |
| **Independent variable** | AI voice human-likeness, with two levels (`human` = high, `robotic` = low), between subjects |
| **Dependent variable** | Score on a 12-question short-answer memory test about the Maasai Mara, taken right after the lesson. One point per correct answer (0–12). |
| **Held constant** | Script and facts, the on-screen static image of the Maasai Mara, instructions, test questions and response time. Duration, speech rate, volume and intelligibility are matched as closely as possible. |
| **Possible confounds** | Prior knowledge of the Maasai Mara, English proficiency, hearing or vision access, attention, familiarity with AI. Background screening, random assignment and a standardized testing room help control these. |

The scoring key, acceptable alternative answers and rules for multi-part
questions are fixed before any data is collected. Answers are scored **blind**,
without knowing which group they came from.

## Study design

```
            Eligible adult participants (N = 50)
              Consent and background screening
                            │
                 Random assignment (1:1)
                ┌───────────┴───────────┐
   LOW HUMAN-LIKENESS (n = 25)   HIGH HUMAN-LIKENESS (n = 25)
   Robotic, monotone AI voice    Natural-sounding AI voice
                └───────────┬───────────┘
   Same Maasai Mara script and facts; matched duration, speech rate and volume
     Same static Maasai Mara image on screen in both groups (no avatar)
                            │
                  Immediate memory test
         12 short-answer questions | 5 minutes | score 0–12
                            │
   Blind scoring and comparison of group mean memory scores
```

Each participant sees only one version, so there are no learning or carryover
effects and counterbalancing is not needed. The Maasai Mara was chosen as the
topic because few participants are likely to know its details already. Prior
knowledge is still checked. The script is fact-checked against reliable
sources before recording.

## Audio script

This is the narration recorded for both audio files (`audio/human.mp3` and
`audio/robotic.mp3`). Both voices read exactly this text, word for word:

> The Maasai Mara National Reserve is a wildlife area in southwestern Kenya, in East Africa. It is known for its open landscapes and large animal herds. This introduction explores its location, the meaning of its name, its habitats, and the seasonal journeys of its wildlife.
>
> The reserve lies beside the border with Tanzania. Across this border is Serengeti National Park. Together, these protected areas form part of one connected ecosystem. Although they belong to different countries, animals move between them as conditions change. Their journeys connect the landscapes on both sides of the border.
>
> The name Maasai Mara refers to people and place. Maasai refers to the Maasai people, who have longstanding connections with the region. Mara means spotted in their language. Scattered patches of trees and bushes give the open plains a spotted appearance, providing a visual connection between the name and the landscape.
>
> Much of the reserve is savanna, meaning grassland with scattered trees. However, the landscape also includes woodland, wetlands, and vegetation along riverbanks. These different habitats support a variety of wildlife. Travelling from an open plain towards a river reveals changes in the plants and surrounding scenery.
>
> The reserve is especially famous for the Great Migration. This is the annual movement of large herds through the wider Serengeti and Mara ecosystem. It is a continuing seasonal journey, rather than a single event. Animals move through different areas as the resources available to them change.
>
> Wildebeest are the animals most closely associated with this migration. Despite their large heads and cattle-like appearance, they are a type of antelope. Zebras also take part in the journey. Their striped bodies can be seen among the darker shapes of the wildebeest moving across the plains.
>
> The herds travel in search of fresh grass and water. Their movements are closely linked to seasonal rainfall, which influences where grass grows. In the Maasai Mara, large visiting herds are commonly associated with July to October. However, arrival and departure times vary with rainfall and grazing conditions.
>
> The Mara River is a well-known feature of the migration route. Herds sometimes gather along its banks before crossing. Moving water makes the journey challenging, and Nile crocodiles living in the river can attack crossing animals. Reaching the opposite bank can therefore be a dangerous part of the migration.
>
> Crossings do not happen at predictable moments. A herd may wait near the water before entering. Visitors watching these events are advised to stay inside their vehicles, remain quiet, and avoid blocking the animals. Giving the herds space allows them to choose their route without disturbance.
>
> The Maasai Mara forms part of a landscape connecting wildlife, plants, water, and people. Protecting it involves caring for habitats and keeping routes between them open. The animals' seasonal journeys show why different parts of this ecosystem matter, and how changes in one area can affect life elsewhere.

## Participants

- **Target:** 50 adult volunteers (25 per group), recruited through university
  announcements and student networks (convenience sampling). This is a
  practical target for a class project, not a sample size from a power
  analysis.
- **Inclusion:** aged 18 or over, gives informed consent, understands English
  well enough to follow the lesson.
- **Exclusion:** cannot properly see or hear the materials, took part in the
  pilot, or reports a lot of prior knowledge about the Maasai Mara.

## Procedure

1. **Prepare materials.** Write and fact-check the Maasai Mara lesson, then record
   both versions with identical wording and matched playback. Pilot both for
   clarity, and refine the 12 questions and the scoring rubric.
2. **Recruit and get consent.** Explain the audio lesson and memory test, stress that
   taking part is voluntary and that participants can withdraw before they
   submit anonymously, and get informed consent. Collect only the background
   information needed (approximate English proficiency, familiarity with the
   Maasai Mara, prior AI experience).
3. **Assign and present.** Randomly assign the participant to the low or high
   human-likeness voice. In a quiet room, on the same equipment and with the
   same instructions, they listen to it **once** through headphones while the
   static Maasai Mara image is on screen, with no notes and no replay.
4. **Test memory.** Right after the lesson, the participant answers the same
   12 short-answer questions on their own, within 5 minutes.
5. **Score, analyze and debrief.** Use anonymous participant IDs, score with
   the fixed key while blind to condition, compare the groups, and debrief
   participants about the two types of AI voice.

## The PsychoPy experiment

### What `memory_test.psyexp` does now

1. **Instructions:** tells the participant they will hear a short passage and
   answer questions afterwards. They press `Space` or `Enter` to start.
2. **Lesson:** the assigned recording plays through headphones while a static
   photo of the Maasai Mara National Reserve (`images/static_image.jpg`) is
   shown on screen. The image is the same in both conditions. The routine ends automatically 0.5 s after the
   audio finishes.

Press `Esc` at any time to quit.

At the start, the `assignVoice` code component picks the condition (`human` or
`robotic`) at random:

| Condition | Proposal level | File | Length |
| --------- | -------------- | ---- | ------ |
| `human`   | High human-likeness | `audio/human.mp3`   | ~3 min 18 s |
| `robotic` | Low human-likeness  | `audio/robotic.mp3` | ~3 min 18 s |

### Still to do

- **Memory test not built.** The 12 short-answer questions (5-minute limit)
  are not in `memory_test.psyexp` yet.
- **Assignment is a coin flip,** not a strict 1:1 allocation, so the groups
  may not end up at exactly 25 each. Check the counts as data comes in, or
  switch to a pre-shuffled list of conditions.
- **No background questions yet** (English proficiency, familiarity with the
  Maasai Mara, prior AI experience).

### Project structure

```
Memory Experiment/
├── memory_test.psyexp      # PsychoPy Builder experiment (open this)
├── audio/
│   ├── human.mp3           # Audio script read by the natural-sounding AI voice
│   └── robotic.mp3         # Audio script read by the robotic, monotone AI voice
├── images/
│   └── static_image.jpg    # Maasai Mara photo shown in both conditions while the audio plays
└── data/                   # Results (created when the experiment runs; git-ignored)
```

### Requirements

- [PsychoPy](https://www.psychopy.org/download.html) **2026.2.5** or newer
  (the version used to build and pilot the experiment)
- Headphones for the participant
- A quiet testing room

### Running the experiment

1. Open `memory_test.psyexp` in **PsychoPy Builder**.
2. Click **Run**. (Use **Pilot** mode for test runs.)
3. In the startup dialog, enter the **participant** ID (one is generated
   automatically) and the **session** number.
4. The experiment opens full screen. Hand over to the participant once the
   instructions appear.

Test every participant in the same room, on the same computer and at the same
volume, so the conditions stay comparable.

### Data output

Each run saves files to `data/`, named
`<participant>_memory_test_<date>.csv` (plus `.log` and `.psydat`). Pilot runs
start with `pilot`.

Important columns in the CSV:

| Column                 | Meaning                                    |
| ---------------------- | ------------------------------------------ |
| `participant`          | Participant ID                             |
| `session`              | Session number                             |
| `voiceCondition`       | `human` or `robotic`                       |
| `audioFile`            | Which audio file was played                |
| `audioDurationSeconds` | Length of the audio played, in seconds     |
| `startKey.rt`          | Time taken to start after the instructions |
| `narration.started` / `narration.stopped` | When the audio started and stopped |
| `date`, `psychopyVersion`, `frameRate` | Session details               |

The `data/` folder is in `.gitignore`, so participant data is never committed.

## Analysis plan

1. Score each memory test with the fixed answer key, blind to condition
   (0–12).
2. Compare the mean scores of the two groups with an **independent-samples
   t-test**.
3. Report the mean difference, its **95% confidence interval** and the
   **effect size** (Cohen's *d*).
4. Optionally, explore baseline familiarity with the Maasai Mara and English
   proficiency as covariates.

## Validity

- **Internal validity:** differences in content, length, voice clarity or test
  administration could change memory scores for reasons other than
  human-likeness. To prevent this, the script and testing protocol are
  identical, recordings are piloted for intelligibility and pacing,
  participants are randomly assigned, and scoring is blind with a common key.
  Prior knowledge, English proficiency and AI experience are recorded.
- **External validity:** a university convenience sample, one English-language
  lesson and an immediate test limit how far the results generalize to other
  people, subjects and long-term learning. The study manipulates only the
  voice, so it says nothing about visual human-likeness (for example an
  avatar). Future studies could add other topics, broader samples, delayed
  recall, and a visual avatar manipulation.

## Ethics

- Get informed consent from every participant before they start.
- Participation is voluntary. Participants can withdraw before they submit,
  with no consequences.
- Use anonymous participant IDs only. No names go on the test.
- Store de-identified data securely, limit access to the research team, and
  follow the institution's retention and ethics rules.
- Debrief participants afterwards about the two types of AI voice.

## References

Cross, E. S., & Ramsey, R. (2021). Mind meets machine: Towards a cognitive
science of human-machine interactions. *Trends in Cognitive Sciences, 25*(3),
200–212. https://doi.org/10.1016/j.tics.2020.11.009
