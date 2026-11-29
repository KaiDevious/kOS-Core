import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator
from referencing import Registry, Resource


ROOT = Path(__file__).parents[1]
SCHEMAS = ROOT / "schemas"


def load_schema(name):
    return json.loads((SCHEMAS / name).read_text(encoding="utf-8"))


class SchemaMetaTests(unittest.TestCase):
    def test_every_schema_is_valid_draft_2020_12(self):
        for path in sorted(SCHEMAS.glob("*.schema.json")):
            with self.subTest(schema=path.name):
                schema = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(
                    schema["$schema"],
                    "https://json-schema.org/draft/2020-12/schema",
                )
                Draft202012Validator.check_schema(schema)


class PairingContractTests(unittest.TestCase):
    def setUp(self):
        self.device_schema = load_schema("device-info.schema.json")
        self.pair_schema = load_schema("pairing-request.schema.json")
        self.registry = Registry().with_resource(
            self.device_schema["$id"], Resource.from_contents(self.device_schema)
        )

    def test_valid_pairing_request(self):
        sample = {
            "schema_version": "0.1.0",
            "request_id": "123e4567-e89b-12d3-a456-426614174000",
            "created_at": "2026-11-29T12:00:00Z",
            "expires_at": "2026-11-29T12:03:00Z",
            "requester": {
                "schema_version": "0.1.0",
                "device_id": "device-a",
                "display_name": "kOS Desktop",
                "platform": "desktop",
                "platform_version": "1.0",
                "capabilities": ["local_pairing", "file_transfer"],
            },
            "requested_capabilities": ["file_transfer"],
            "nonce": "0123456789abcdef0123456789abcdef",
        }
        validator = Draft202012Validator(self.pair_schema, registry=self.registry)
        validator.validate(sample)

    def test_pairing_request_rejects_unknown_capability(self):
        sample = {
            "schema_version": "0.1.0",
            "request_id": "123e4567-e89b-12d3-a456-426614174000",
            "created_at": "2026-11-29T12:00:00Z",
            "expires_at": "2026-11-29T12:03:00Z",
            "requester": {
                "schema_version": "0.1.0",
                "device_id": "device-a",
                "display_name": "kOS Desktop",
                "platform": "desktop",
                "platform_version": "1.0",
                "capabilities": ["local_pairing"],
            },
            "requested_capabilities": ["admin_shell"],
            "nonce": "0123456789abcdef0123456789abcdef",
        }
        validator = Draft202012Validator(self.pair_schema, registry=self.registry)
        with self.assertRaises(Exception):
            validator.validate(sample)

    def test_approval_requires_grants_but_denial_forbids_them(self):
        schema = load_schema("pairing-decision.schema.json")
        validator = Draft202012Validator(schema)
        base = {
            "schema_version": "0.1.0",
            "request_id": "123e4567-e89b-12d3-a456-426614174000",
            "decision": "approve",
            "decided_at": "2026-11-29T12:00:00Z",
            "granted_capabilities": ["file_transfer"],
        }
        validator.validate(base)
        denied = dict(base, decision="deny")
        with self.assertRaises(Exception):
            validator.validate(denied)

    def test_revoked_trust_record_requires_timestamp(self):
        schema = load_schema("trusted-device.schema.json")
        validator = Draft202012Validator(schema)
        record = {
            "schema_version": "0.1.0",
            "device_id": "device-a",
            "display_name": "kOS Desktop",
            "identity_fingerprint": "sha256:" + ("a" * 64),
            "paired_at": "2026-11-29T12:00:00Z",
            "status": "revoked",
            "granted_capabilities": [],
        }
        with self.assertRaises(Exception):
            validator.validate(record)
        record["revoked_at"] = "2026-11-29T12:01:00Z"
        validator.validate(record)



class DeviceAndSyncContractTests(unittest.TestCase):
    def test_device_info_rejects_unknown_fields_and_capabilities(self):
        schema = load_schema("device-info.schema.json")
        validator = Draft202012Validator(schema)
        device = {
            "schema_version": "0.1.0",
            "device_id": "device-a",
            "display_name": "kOS Desktop",
            "platform": "desktop",
            "platform_version": "1.0",
            "capabilities": ["local_pairing", "appearance_sync"],
        }
        validator.validate(device)
        with self.assertRaises(Exception):
            validator.validate(dict(device, private_key="never-include"))
        invalid = dict(device, capabilities=["root_shell"])
        with self.assertRaises(Exception):
            validator.validate(invalid)

    def test_sync_manifest_accepts_metadata_and_rejects_secrets(self):
        schema = load_schema("sync-manifest.schema.json")
        validator = Draft202012Validator(schema)
        manifest = {
            "schema_version": "0.1.0",
            "device_id": "device-a",
            "generated_at": "2026-11-29T12:00:00Z",
            "records": [{
                "record_id": "appearance-1",
                "category": "appearance",
                "revision": 1,
                "updated_at": "2026-11-29T11:59:00Z",
                "content_digest": "a" * 64,
                "content_size": 128,
                "media_type": "application/json",
            }],
        }
        validator.validate(manifest)
        manifest["records"][0]["access_token"] = "never-include"
        with self.assertRaises(Exception):
            validator.validate(manifest)

if __name__ == "__main__":
    unittest.main()
