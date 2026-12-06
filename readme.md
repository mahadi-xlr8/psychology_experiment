# Memory Experiment: Human-like vs. Robotic AI Voice

A PsychoPy experiment for a psychology assignment. It tests whether the **voice
of an AI narrator** affects how well people **remember and learn** spoken
information.

Participants listen to the same short passage read by one of two AI-generated
voices, and then answer questions about what they heard:

- **Human-like AI voice**: natural, expressive speech
- **Robotic AI voice**: flat, synthetic speech

## Research question

> Does listening to a human-like AI voice, compared with a robotic AI voice,
> change how much of a spoken passage people remember?

- **Independent variable:** voice type (`human` or `robotic`), tested between
  subjects
- **Dependent variable:** memory performance on questions about the passage
- **Hypothesis (H1):** participants who hear the human-like voice will remember
  more than participants who hear the robotic voice.
- **Null hypothesis (H0):** voice type has no effect on memory performance.

## Procedure

1. **Instructions:** the participant is told they will hear a short audio
   passage and answer questions about it afterwards. They press `Space` or
   `Enter` to begin.
2. **Listening:** the passage plays through headphones while a static image is
   shown on screen. The routine ends automatically 0.5 s after the audio
   finishes.
3. **Memory test:** the participant answers questions about the passage's
   content. *(This part is not in `memory_test.psyexp` yet.)*

Press `Esc` at any time to quit the experiment.

### Condition assignment

When the experiment starts, each participant is **randomly assigned** to one
condition (`human` or `robotic`) by the `assignVoice` code component. Both
recordings use the same script and are almost the same length, so voice type is
the only thing that differs between conditions.

| Condition | File                | Length    |
| --------- | ------------------- | --------- |
| Human-like | `audio/human.mp3`   | ~3 min 18 s |
| Robotic   | `audio/robotic.mp3` | ~3 min 18 s |

Assignment is a coin flip, not counterbalanced, so group sizes may end up
uneven. Check the counts as data comes in.

## Project structure

```
Memory Experiment/
├── memory_test.psyexp      # PsychoPy Builder experiment (open this)
├── audio/
│   ├── human.mp3           # Passage read by the human-like AI voice
│   └── robotic.mp3         # Passage read by the robotic AI voice
├── images/
│   └── static_image.jpg    # Image shown on screen while the audio plays
└── data/                   # Results (created when the experiment runs; git-ignored)
```

## Requirements

- [PsychoPy](https://www.psychopy.org/download.html) **2026.2.5** or newer
  (the version used to build and pilot the experiment)
- Headphones for the participant
- A quiet testing room

## Running the experiment

1. Open `memory_test.psyexp` in **PsychoPy Builder**.
2. Click **Run**. (Use **Pilot** mode for test runs.)
3. In the startup dialog, enter the **participant** ID (one is generated
   automatically) and the **session** number.
4. The experiment opens full screen. Hand over to the participant once the
   instructions appear.

Run each participant in the same room, on the same computer and at the same
volume so the conditions stay comparable.

## Data output

Each run saves files to `data/`, named
`<participant>_memory_test_<date>.csv` (plus `.log` and `.psydat`). Pilot runs
have the `pilot` prefix.

Important columns in the CSV:

| Column                 | Meaning                                   |
| ---------------------- | ----------------------------------------- |
| `participant`          | Participant ID                            |
| `session`              | Session number                            |
| `voiceCondition`       | `human` or `robotic`                      |
| `audioFile`            | Which audio file was played               |
| `audioDurationSeconds` | Length of the audio played, in seconds    |
| `startKey.rt`          | Time taken to start after the instructions |
| `narration.started` / `narration.stopped` | When the audio started and stopped |
| `date`, `psychopyVersion`, `frameRate` | Session details              |

The `data/` folder is in `.gitignore`, so participant data is never committed
to the repository.

## Analysis plan

1. Score each participant's memory test (for example, the number of correct
   answers).
2. Compare the mean scores of the `human` and `robotic` groups with an
   **independent-samples t-test**. If the scores are not normally distributed,
   use a **Mann–Whitney U test** instead.
3. Report the effect size (Cohen's *d*) as well as the *p*-value.

## Ethics

- Get informed consent from every participant before they start.
- Tell participants they can stop at any time (`Esc`) with no consequences.
- Store data anonymously, using participant IDs only and no names.
- Debrief participants afterwards and explain the purpose of the study.
