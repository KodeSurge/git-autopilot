"""
Unit tests for docker-compose.yml files.

Verifies that:
1. The rust docker-compose.yml contains a 'docling' service
   with the correct image and port mapping.
2. The existing 'autopilot' service remains unchanged.
3. Both files are valid YAML with version 3.8.
"""

import os
import unittest
import yaml

# Resolve paths relative to the repository root
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUST_COMPOSE = os.path.join(REPO_ROOT, "rust", "docker-compose.yml")
GO_NODEJS_COMPOSE = os.path.join(REPO_ROOT, "go_nodejs", "docker-compose.yml")

EXPECTED_DOCLENT_IMAGE = "ghcr.io/docling-project/docling-rs-serve:2.8"
EXPECTED_DOCLENT_PORTS = ["5001:5001"]


def load_compose(path):
    """Load and return parsed YAML data from a docker-compose file."""
    with open(path) as f:
        return yaml.safe_load(f)


class TestDoclingService(unittest.TestCase):
    """Verify the docling service is correctly defined in both compose files."""

    def test_rust_docling_image(self):
        data = load_compose(RUST_COMPOSE)
        docling = data["services"]["docling"]
        self.assertEqual(docling["image"], EXPECTED_DOCLENT_IMAGE)

    def test_rust_docling_ports(self):
        data = load_compose(RUST_COMPOSE)
        docling = data["services"]["docling"]
        self.assertEqual(docling["ports"], EXPECTED_DOCLENT_PORTS)

    def test_go_nodejs_docling_image(self):
        data = load_compose(GO_NODEJS_COMPOSE)
        docling = data["services"]["docling"]
        self.assertEqual(docling["image"], EXPECTED_DOCLENT_IMAGE)

    def test_go_nodejs_docling_ports(self):
        data = load_compose(GO_NODEJS_COMPOSE)
        docling = data["services"]["docling"]
        self.assertEqual(docling["ports"], EXPECTED_DOCLENT_PORTS)

    def test_rust_services_contain_autopilot_and_docling(self):
        data = load_compose(RUST_COMPOSE)
        self.assertIn("autopilot", data["services"])
        self.assertIn("docling", data["services"])

    def test_go_nodejs_services_contain_autopilot_and_docling(self):
        data = load_compose(GO_NODEJS_COMPOSE)
        self.assertIn("autopilot", data["services"])
        self.assertIn("docling", data["services"])


class TestAutopilotServiceUnchanged(unittest.TestCase):
    """Verify the existing autopilot service definitions are unchanged."""

    def test_rust_autopilot_build(self):
        data = load_compose(RUST_COMPOSE)
        autopilot = data["services"]["autopilot"]
        # Rust env builds from a local Dockerfile
        self.assertIn("build", autopilot)
        self.assertEqual(autopilot["build"]["dockerfile"], "Dockerfile")

    def test_rust_autopilot_ports(self):
        data = load_compose(RUST_COMPOSE)
        autopilot = data["services"]["autopilot"]
        self.assertEqual(autopilot["ports"], ["8081:8081"])

    def test_rust_autopilot_privileged(self):
        data = load_compose(RUST_COMPOSE)
        autopilot = data["services"]["autopilot"]
        self.assertTrue(autopilot["privileged"])

    def test_go_nodejs_autopilot_image(self):
        data = load_compose(GO_NODEJS_COMPOSE)
        autopilot = data["services"]["autopilot"]
        self.assertEqual(autopilot["image"], "kodesurge/autopilot-go:latest")

    def test_go_nodejs_autopilot_ports(self):
        data = load_compose(GO_NODEJS_COMPOSE)
        autopilot = data["services"]["autopilot"]
        self.assertEqual(autopilot["ports"], ["8081:8081"])

    def test_go_nodejs_autopilot_privileged(self):
        data = load_compose(GO_NODEJS_COMPOSE)
        autopilot = data["services"]["autopilot"]
        self.assertTrue(autopilot["privileged"])


class TestYAMLStructure(unittest.TestCase):
    """Verify YAML structure and version."""

    def test_rust_version(self):
        data = load_compose(RUST_COMPOSE)
        self.assertEqual(data["version"], "3.8")

    def test_go_nodejs_version(self):
        data = load_compose(GO_NODEJS_COMPOSE)
        self.assertEqual(data["version"], "3.8")


if __name__ == "__main__":
    unittest.main()
