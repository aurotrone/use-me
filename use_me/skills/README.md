# use_me.skills

The `use-me` agent skill and its installer, behind the `use-me skill` command:

- `use-me/SKILL.md`: the skill. It is the `SKILL.md` of the pinned browser-harness release under the Use Me
  name; `scripts/sync_browser_harness_skill.py` regenerates it and the repo copy in `skills/use-me/` from the
  installed harness. Bump the pin, `uv sync`, rerun the script.
- `use_me.py`: the renaming (name, description, OpenClaw install metadata).
- `install.py`: `use-me skill show` prints the skill. `use-me skill install` writes it to `~/.agents` and to
  each supported agent you have installed; `--target NAME` picks one, `--path DIR` a custom location.

The other skills (`cloud`, `open-source`, `qa`, `remote-browser`, `x402`) live in the repo's `skills/` directory.
