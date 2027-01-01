#!/usr/bin/env python3
import argparse
import json
import sys


def run_checks(config: dict) -> list[dict]:
    findings = []

    if config.get("ssh_password_auth") is True:
        findings.append({
            "check": "ssh_password_auth",
            "severity": "HIGH",
            "message": "SSH password authentication is enabled. Prefer key-based auth."
        })

    if config.get("debug_mode") is True:
        findings.append({
            "check": "debug_mode",
            "severity": "MEDIUM",
            "message": "Debug mode is enabled. Disable it in production environments."
        })

    if config.get("backups_enabled") is False:
        findings.append({
            "check": "backups_enabled",
            "severity": "HIGH",
            "message": "Automated backups are disabled."
        })

    if config.get("tls_enabled") is False:
        findings.append({
            "check": "tls_enabled",
            "severity": "HIGH",
            "message": "TLS is disabled for this service."
        })

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Baseline security config auditor.")
    parser.add_argument("--target", required=True, help="Path to JSON config file")
    args = parser.parse_args()

    try:
        with open(args.target, "r", encoding="utf-8") as f:
            config = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Error loading config: {exc}", file=sys.stderr)
        return 1

    findings = run_checks(config)
    print(json.dumps({"target": args.target, "findings": findings}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
