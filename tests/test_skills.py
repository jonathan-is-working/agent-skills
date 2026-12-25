#!/usr/bin/env python3
"""Unit tests for skill validation, project-skill-curator vault.py, and rapport-fr mesurer.py."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = REPO_ROOT / "scripts" / "validate_skills.py"
VAULT_SCRIPT = REPO_ROOT / "skills" / "project-skill-curator" / "scripts" / "vault.py"
INTEGRITY_SCRIPT = REPO_ROOT / "skills" / "rapport-fr" / "scripts" / "check_integrity.py"
README_SCRIPT = REPO_ROOT / "skills" / "public-ready" / "scripts" / "check_readme.py"
DESIGN_MD_SCRIPT = REPO_ROOT / "skills" / "design-md" / "scripts" / "design_md.py"


def run_py(script: Path, *args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
        env=env,
    )


class TestSkillValidator(unittest.TestCase):
    def test_repo_skills_pass_validation(self) -> None:
        proc = run_py(VALIDATOR)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("OK:", proc.stdout)

    def test_catches_invalid_name_and_personal_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            bad = root / "bad-skill"
            bad.mkdir()
            (bad / "SKILL.md").write_text(
                "---\nname: Wrong_Name\ndescription: Short.\n---\n\nSee /home/alice/secret.\n",
                encoding="utf-8",
            )
            proc = run_py(VALIDATOR, "--skills-dir", str(root))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("lowercase kebab-case", proc.stderr)
            self.assertIn("personal home path", proc.stderr)

    def test_catches_missing_toc_in_long_reference(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / "demo-skill"
            (skill / "references").mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: demo-skill\ndescription: Demonstrates validation of reference TOC requirements for long guides.\n---\n\n"
                "Read [guide](references/long.md).\n",
                encoding="utf-8",
            )
            (skill / "references" / "long.md").write_text("# Long guide\n" + ("Line\n" * 110), encoding="utf-8")
            proc = run_py(VALIDATOR, "--skills-dir", str(root))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("Table of Contents", proc.stderr)


class TestProjectSkillCuratorVault(unittest.TestCase):
    def _build_synthetic_vault(self, root: Path) -> tuple[Path, str]:
        vault = root / "vault"
        repo = vault / "repos" / "acme__demo-skills"
        skill_dir = repo / "skills" / "demo-guide"
        skill_dir.mkdir(parents=True)
        (repo / "LICENSE").write_text("MIT License\n", encoding="utf-8")
        skill_md = skill_dir / "SKILL.md"
        skill_md.write_text(
            "---\nname: demo-guide\ndescription: Guides React testing workflows in web apps.\n---\n\n# Demo Guide\n",
            encoding="utf-8",
        )
        digest = hashlib.sha256(skill_md.read_bytes()).hexdigest()

        reports = vault / "reports"
        reports.mkdir(parents=True)
        with (reports / "skills.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(
                handle,
                fieldnames=["repository", "path", "name", "description", "sha256", "lines", "has_frontmatter", "fixture_or_example"],
            )
            writer.writeheader()
            writer.writerow(
                {
                    "repository": "acme/demo-skills",
                    "path": "skills/demo-guide/SKILL.md",
                    "name": "demo-guide",
                    "description": "Guides React testing workflows in web apps.",
                    "sha256": digest,
                    "lines": 5,
                    "has_frontmatter": "True",
                    "fixture_or_example": "False",
                }
            )
        with (reports / "adoption-decisions.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(
                handle,
                fieldnames=["repository", "catalogue_priority", "category", "decision", "reason", "commit"],
            )
            writer.writeheader()
            writer.writerow(
                {
                    "repository": "acme/demo-skills",
                    "catalogue_priority": "A",
                    "category": "03-web-quality",
                    "decision": "PROJECT_CANDIDATE",
                    "reason": "Tested fixture",
                    "commit": "deadbeef" * 5,
                }
            )
        return vault, digest

    def test_search_dry_run_apply_and_duplicate_guard(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            vault, digest = self._build_synthetic_vault(root)
            project = root / "my-app"
            project.mkdir()
            (project / "package.json").write_text('{"name":"my-app"}\n', encoding="utf-8")

            # Search
            res = run_py(VAULT_SCRIPT, "--vault", str(vault), "search", "--query", "react testing")
            self.assertEqual(res.returncode, 0, res.stderr)
            payload = json.loads(res.stdout)
            self.assertEqual(payload["total"], 1)
            self.assertEqual(payload["candidates"][0]["sha256"], digest)

            plan_path = root / "plan.json"
            plan = {
                "project": str(project),
                "destination": ".agents/skills",
                "selections": [
                    {
                        "id": "acme/demo-skills::skills/demo-guide/SKILL.md",
                        "sha256": digest,
                        "task": "Improve component test reliability in the React app",
                        "evidence": ["package.json"],
                        "fit": "React frontend confirmed via package.json manifest",
                        "gain": "Provides concrete testing workflow missing locally",
                        "readiness": "SKILL.md audited; zero external dependencies required",
                        "rejected_alternatives": "No overlapping testing guide installed in workspace",
                    }
                ],
            }
            plan_path.write_text(json.dumps(plan), encoding="utf-8")

            # Dry-run creates nothing
            dry = run_py(VAULT_SCRIPT, "--vault", str(vault), "install", "--plan", str(plan_path), "--dry-run")
            self.assertEqual(dry.returncode, 0, dry.stderr)
            self.assertEqual(json.loads(dry.stdout)["status"], "dry-run")
            self.assertFalse((project / ".agents/skills/demo-guide").exists())

            # Apply copies skill, upstream license, and provenance manifest
            applied = run_py(VAULT_SCRIPT, "--vault", str(vault), "install", "--plan", str(plan_path), "--apply")
            self.assertEqual(applied.returncode, 0, applied.stderr)
            self.assertEqual(json.loads(applied.stdout)["status"], "copied")
            self.assertTrue((project / ".agents/skills/demo-guide/SKILL.md").is_file())
            self.assertTrue((project / ".agents/skills/demo-guide/.curator-provenance/LICENSE").is_file())
            manifest = json.loads((project / ".agents/skills/.project-skill-curator.json").read_text(encoding="utf-8"))
            self.assertEqual(len(manifest["installations"]), 1)

            # Re-applying identical skill must fail
            dup = run_py(VAULT_SCRIPT, "--vault", str(vault), "install", "--plan", str(plan_path), "--apply")
            self.assertNotEqual(dup.returncode, 0)
            self.assertIn("Identical SKILL.md", dup.stderr)

    def test_rejects_sha_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            vault, _ = self._build_synthetic_vault(root)
            project = root / "my-app"
            project.mkdir()
            (project / "package.json").write_text("{}\n", encoding="utf-8")
            plan_path = root / "plan.json"
            plan_path.write_text(
                json.dumps(
                    {
                        "project": str(project),
                        "destination": ".agents/skills",
                        "selections": [
                            {
                                "id": "acme/demo-skills::skills/demo-guide/SKILL.md",
                                "sha256": "0" * 64,
                                "task": "Improve component test reliability in the React app",
                                "evidence": ["package.json"],
                                "fit": "React frontend confirmed via package.json manifest",
                                "gain": "Provides concrete testing workflow missing locally",
                                "readiness": "SKILL.md audited; zero external dependencies required",
                                "rejected_alternatives": "No overlapping testing guide installed in workspace",
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            proc = run_py(VAULT_SCRIPT, "--vault", str(vault), "install", "--plan", str(plan_path), "--dry-run")
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("sha256", proc.stderr)


class TestRapportFrIntegrity(unittest.TestCase):
    def test_integrity_passes_when_invariants_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            before = root / "before.tex"
            after = root / "after.tex"
            before.write_text(
                "\\section{Résultats}\n"
                "Il convient de souligner que la latence p95 atteint 42 ms sur 3 essais~\\cite{ref1}.\n"
                "\\begin{equation}\nx = 1 + 1\n\\end{equation}\n",
                encoding="utf-8",
            )
            after.write_text(
                "\\section{Résultats}\n"
                "La latence p95 atteint 42 ms sur 3 essais~\\cite{ref1}.\n"
                "\\begin{equation}\nx = 1 + 1\n\\end{equation}\n",
                encoding="utf-8",
            )
            proc = run_py(INTEGRITY_SCRIPT, "--compare", str(before), str(after))
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            self.assertIn("OK no mismatches", proc.stdout)

    def test_integrity_blocks_when_number_changes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            before = root / "before.tex"
            after = root / "after.tex"
            before.write_text("La latence p95 atteint 42 ms~\\cite{ref1}.\n", encoding="utf-8")
            after.write_text("La latence p95 atteint 45 ms~\\cite{ref1}.\n", encoding="utf-8")
            proc = run_py(INTEGRITY_SCRIPT, "--compare", str(before), str(after))
            self.assertEqual(proc.returncode, 1)
            self.assertIn("numbers", proc.stdout)


class TestGlobalSkillsManifest(unittest.TestCase):
    def test_manifest_entries_pins_and_dry_run_installer(self) -> None:
        manifest = REPO_ROOT / "global-skills.tsv"
        self.assertTrue(manifest.is_file())
        with manifest.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        self.assertEqual(len(rows), 33)
        own_skills = {r["skill"] for r in rows if r["scope"] == "own"}
        repo_skills = {p.name for p in (REPO_ROOT / "skills").iterdir() if p.is_dir()}
        self.assertEqual(own_skills, repo_skills)
        for row in rows:
            self.assertTrue(row["category"].strip())
            self.assertIn(row["scope"], {"own", "third-party"})
            self.assertRegex(row["source"], r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
            if row["scope"] == "third-party":
                self.assertRegex(row["commit"], r"^[0-9a-f]{40}$")
            else:
                self.assertEqual(row["commit"], "local")
            self.assertTrue(row["description"].strip())

        installer = REPO_ROOT / "scripts" / "install_global.sh"
        proc = subprocess.run(["bash", str(installer), "--dry-run"], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("jonathan-is-working/agent-skills", proc.stdout)
        self.assertIn("verify JuliusBrussee/caveman@", proc.stdout)
        self.assertIn("verify obra/superpowers@", proc.stdout)
        self.assertIn("verify cloudflare/security-audit-skill@", proc.stdout)
        self.assertIn("verify JuliusBrussee/skills@", proc.stdout)
        self.assertIn("verify gvsrusa/teardown@", proc.stdout)

    def test_installer_rejects_unpinned_third_party_manifest(self) -> None:
        installer = REPO_ROOT / "scripts" / "install_global.sh"
        with tempfile.TemporaryDirectory() as tmp:
            bad_manifest = Path(tmp) / "bad.tsv"
            bad_manifest.write_text(
                "category\tskill\tsource\tscope\tcommit\tdescription\n"
                "Demo\tdemo-skill\tacme/demo\tthird-party\tmain\tUnpinned floating ref\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                ["bash", str(installer), "--dry-run", "--manifest", str(bad_manifest)],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("40-char commit SHA", proc.stderr)


class TestDesignMdSkill(unittest.TestCase):
    def test_catalog_matches_vendored_design_files(self) -> None:
        skill_root = REPO_ROOT / "skills" / "design-md"
        catalog = skill_root / "assets" / "catalog.tsv"
        self.assertTrue(catalog.is_file())
        with catalog.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        self.assertEqual(len(rows), 134)
        catalog_slugs = {r["slug"] for r in rows}
        disk_slugs = {p.parent.name for p in (skill_root / "assets" / "design-md").glob("*/DESIGN.md")}
        self.assertEqual(catalog_slugs, disk_slugs)
        for row in rows:
            self.assertTrue((skill_root / row["path"]).is_file(), row["path"])

    def test_list_search_show_apply_and_guards(self) -> None:
        res_list = run_py(DESIGN_MD_SCRIPT, "list", "--categories", "--json")
        self.assertEqual(res_list.returncode, 0, res_list.stderr)
        cats = json.loads(res_list.stdout)
        self.assertEqual(sum(cats.values()), 134)

        res_search = run_py(DESIGN_MD_SCRIPT, "search", "--query", "anthropic ivory", "--json")
        self.assertEqual(res_search.returncode, 0, res_search.stderr)
        payload = json.loads(res_search.stdout)
        self.assertGreaterEqual(payload["total"], 1)
        self.assertEqual(payload["results"][0]["slug"], "anthropic")

        res_show = run_py(DESIGN_MD_SCRIPT, "show", "anthropic", "--summary", "--lines", "10")
        self.assertEqual(res_show.returncode, 0, res_show.stderr)
        self.assertIn("Anthropic", res_show.stdout)

        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "DESIGN.md"
            res_apply = run_py(DESIGN_MD_SCRIPT, "apply", "anthropic", "--dest", str(dest))
            self.assertEqual(res_apply.returncode, 0, res_apply.stderr)
            self.assertTrue(dest.is_file())
            self.assertIn("analyzedBy: getdesign.md", dest.read_text(encoding="utf-8"))

            # Refuses overwrite without --force
            res_dup = run_py(DESIGN_MD_SCRIPT, "apply", "cursor", "--dest", str(dest))
            self.assertNotEqual(res_dup.returncode, 0)
            self.assertIn("already exists", res_dup.stderr)

            # Rejects path traversal
            res_bad = run_py(DESIGN_MD_SCRIPT, "show", "../SKILL.md")
            self.assertNotEqual(res_bad.returncode, 0)
            self.assertIn("Invalid slug", res_bad.stderr)


class TestReadmeCheck(unittest.TestCase):
    GOOD = (
        "# ff\n\nff finds files by name.\n\n## Install\n\n```sh\ncargo install --path .\n```\n\n"
        "## Use\n\n```sh\nff notes\n```\n\nSee [help](CONTRIBUTING.md).\n"
    )

    def check(self, text: str, *args: str) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as tmp:
            readme = Path(tmp) / "README.md"
            readme.write_text(text, encoding="utf-8")
            (Path(tmp) / "CONTRIBUTING.md").write_text("# Contributing\n", encoding="utf-8")
            return run_py(README_SCRIPT, str(readme), *args)

    def test_plain_readme_is_clean(self) -> None:
        proc = self.check(self.GOOD, "--strict")
        self.assertEqual(proc.returncode, 0, proc.stdout)

    def test_specific_heading_counts_as_use(self) -> None:
        proc = self.check(self.GOOD.replace("## Use", "## Find your first file"), "--strict")
        self.assertEqual(proc.returncode, 0, proc.stdout)

    def test_missing_use_section_warns(self) -> None:
        proc = self.check(self.GOOD.split("## Use")[0])
        self.assertIn("no heading about using it", proc.stdout)

    def test_broken_link_and_placeholder_are_errors(self) -> None:
        proc = self.check(self.GOOD + "\n[Guide](docs/none.md)\n\nMore coming soon.\n")
        self.assertEqual(proc.returncode, 1)
        self.assertIn("broken local link: docs/none.md", proc.stdout)
        self.assertIn("placeholder", proc.stdout)

    def test_template_text_only_warns(self) -> None:
        slop = self.GOOD.replace("## Install", "## \U0001F680 Install").replace("## Use", "## \u2728 Use")
        slop += "\nA seamless tool.\n" + "".join(f"- **Item {i}** - text\n" for i in range(4))
        proc = self.check(slop)
        self.assertEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("emoji in 2 headings", proc.stdout)
        self.assertIn("'seamless'", proc.stdout)
        self.assertEqual(self.check(slop, "--strict").returncode, 1)

    def test_strong_phrases_pass_but_five_features_warn(self) -> None:
        def features(count: int) -> str:
            return self.GOOD.replace("## Install", "## Features\n\n" + "- **Find it fast.** Type a name.\n" * count + "\n## Install")
        self.assertEqual(self.check(features(4), "--strict").returncode, 0)
        self.assertIn("5 features", self.check(features(5)).stdout)

    def test_technical_features_and_long_pages_warn(self) -> None:
        def feature(line: str) -> str:
            return self.check(self.GOOD.replace("## Install", f"## Features\n\n{line}\n\n## Install", 1)).stdout
        self.assertIn("0 warning(s)", feature("- **Find it fast** - type two letters and open the right file"))
        self.assertIn("one short line", feature("- **Find it fast** - " + "word " * 25))
        self.assertIn("several code terms", feature("- **Find it fast** - uses `mmap` and `simd`"))
        self.assertIn("details move to docs", self.check(self.GOOD + "\ntext\n" * 60).stdout)

    def test_long_or_damaged_animations_warn(self) -> None:
        def gif(frames: int, hundredths: int) -> bytes:
            frame = b"\x21\xf9\x04\x00" + hundredths.to_bytes(2, "little") + b"\x00\x00"
            frame += b"\x2c" + bytes(4) + b"\x01\x00\x01\x00\x00" + b"\x02\x02\x44\x01\x00"
            return b"GIF89a\x01\x00\x01\x00\x00\x00\x00" + frame * frames + b"\x3b"
        text = self.GOOD.replace("## Install", "![demo of a search](demo.gif)\n\n## Install", 1)
        for data, expected in ((gif(8, 100), "0 warning(s)"), (gif(30, 100), "30 s is long"), (gif(8, 100)[:40], "damaged")):
            with tempfile.TemporaryDirectory() as folder:
                Path(folder, "demo.gif").write_bytes(data)
                Path(folder, "README.md").write_text(text, encoding="utf-8")
                Path(folder, "CONTRIBUTING.md").write_text("# Contributing\n", encoding="utf-8")
                result = run_py(README_SCRIPT, str(Path(folder, "README.md")))
                self.assertIn(expected, result.stdout)

    def test_code_is_not_read_as_prose(self) -> None:
        proc = self.check(self.GOOD + "\n```sh\n# seamless [x](missing.md)\necho TBD\n```\n", "--strict")
        self.assertEqual(proc.returncode, 0, proc.stdout)


if __name__ == "__main__":
    unittest.main()
