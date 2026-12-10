# Voice Transcript Timing Auditor

**GOVIND AI LABS — Govind Singh Kushwah**

Measure gaps, overlapping intervals and speech coverage in fictional timestamped voice transcripts; no audio processing or personal data required.

## Quick start

Python 3.10+; no external packages or network calls.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Example input and output

See `examples/input.json` and `examples/output.json`. The CLI reads a JSON file and emits JSON; malformed input exits 2.

## Verified execution

7 local unit tests passed; CLI output matched the expected synthetic example. Malformed JSON exits 2. Remote CI not yet run. See TEST_REPORT.txt.

## Scope and limitations

Offline educational utility using fictional input only. Not a production service, autonomous AI agent or live integration. No external service access, candidate decisions or real data. The checkpoint checker, where applicable, detects inconsistency rather than authenticating logs; lexical patterns and identifiers are not comprehensive privacy or identity guarantees.

## Research context and attribution

- [SunnetworkAIteam/recruiter-ai-agent](https://github.com/SunnetworkAIteam/recruiter-ai-agent) — root license metadata: unreported.
- [FoloUp/FoloUp](https://github.com/FoloUp/FoloUp) — root license metadata: MIT.
- [nishant25kr/AI-InterviewPlatform](https://github.com/nishant25kr/AI-InterviewPlatform) — root license metadata: unreported.
- [livekit/agents](https://github.com/livekit/agents) — root license metadata: Apache-2.0.
- [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) — root license metadata: BSD-2-Clause.

Independently written with AI assistance; no upstream source code, models, data or assets copied or bundled. Upstream licenses remain with their respective owners. Original contribution: MIT, as authorized by the repository owner.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
