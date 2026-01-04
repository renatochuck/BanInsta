#!/usr/bin/env python3
# ============================================
# BanInsta X - SIMULATION TOOL (DEMO ONLY)
# Author: Demo / Portfolio
# ============================================

import random
import time
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, BarColumn, TimeRemainingColumn
from rich.text import Text

console = Console()

# ---------------- DISCLAIMER ----------------
def disclaimer():
    text = Text()
    text.append("SIMULATION TOOL ONLY\n\n", style="bold red")
    text.append(
        "• hacking\n"
        "• reporting\n"
        "• brute force\n"
        "• phishing\n"
        "• real social media interaction\n\n"
        "Educational / Demo / Good use only\n",
        style="white"
    )
    console.print(Panel(text, title="⚠ LEGAL DISCLAIMER ⚠", border_style="red"))
    time.sleep(2)
    console.clear()

# ---------------- BANNER ----------------
def banner():
    art = """
▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
▓▓      ◉            ◉      ▓▓
▓▓           ▄▄▄▄▄            ▓▓
▓▓         ▄████████▄          ▓▓
▓▓           ▀████▀            ▓▓
▓▓              ▀▀             ▓▓
▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
"""
    console.print(art, style="bold green")
    console.print("[bold cyan]BanInsta X[/bold cyan]  [green]Simulation Engine Online[/green]")
    console.print("[dim]Neural UI | Stealth Mode | Demo Environment[/dim]\n")
    time.sleep(1)

# ---------------- SYSTEM INFO ----------------
def system_status():
    table = Table(title="SYSTEM STATUS", show_header=False)
    table.add_row("Session ID", hex(random.randint(100000, 999999)))
    table.add_row("Kernel", "Kali Linux (simulated)")
    table.add_row("AI Core", "v3.9-demo")
    table.add_row("Time", datetime.now().strftime("%H:%M:%S"))
    table.add_row("Threat Level", "LOW (Simulation)")
    console.print(table)

# ---------------- MENUS ----------------
def main_menu():
    table = Table(title="PLATFORM MATRIX")
    table.add_column("ID")
    table.add_column("Platform")
    table.add_row("1", "Instagram")
    table.add_row("0", "Exit")
    console.print(table)
    return input("Select › ")

def instagram_menu():
    table = Table(title="INSTAGRAM MODULES")
    table.add_column("ID")
    table.add_column("Module")
    table.add_row("1", "Mass Report Simulator")
    table.add_row("2", "Phishing Page (Locked)")
    table.add_row("3", "Brute Force (Locked)")
    table.add_row("0", "Back")
    console.print(table)
    return input("Select › ")

def report_reason_menu():
    reasons = [
        "Pretending to be me",
        "Pretending to be someone I know",
        "Fake account",
        "Scam or fraud",
        "Harassment or bullying",
        "Hate speech",
        "Nudity or sexual content",
        "Violence",
        "Intellectual property violation",
        "Other",
    ]
    table = Table(title="REPORT REASONS (SIMULATED)")
    table.add_column("ID")
    table.add_column("Reason")
    for i, r in enumerate(reasons, 1):
        table.add_row(str(i), r)
    console.print(table)
    choice = int(input("Choose › "))
    return reasons[choice - 1]

# ---------------- FAKE ENGINE ----------------
def simulate_reporting(username, count, reason):
    console.print("\n[bold yellow]AI analyzing target profile...[/bold yellow]")
    time.sleep(1)
    console.print("[green]Risk vector generated[/green]\n")

    with Progress(
        "[progress.description]{task.description}",
        BarColumn(),
        "[progress.percentage]{task.percentage:>3.0f}%",
        TimeRemainingColumn(),
    ) as progress:
        task = progress.add_task("Deploying simulated reports", total=count)
        for _ in range(count):
            time.sleep(random.uniform(0.01, 0.03))
            progress.advance(task)

    for _ in range(5):
        console.print(
            f"[green][+][/green] anon_{random.randint(1000,9999)} | "
            f"{random.choice(['iPhone','Android','Pixel'])} | "
            f"reported {username}"
        )

    outcome = random.choice([
        "No Action",
        "Shadow Restricted",
        "Temporarily Locked",
        "Permanently Disabled"
    ])

    confidence = random.randint(60, 95)

    result = Table(title="OPERATION RESULT")
    result.add_column("Field")
    result.add_column("Value")
    result.add_row("Target", username)
    result.add_row("Reports", str(count))
    result.add_row("Reason", reason)
    result.add_row("AI Confidence", f"{confidence}%")
    result.add_row("Outcome", f"{outcome} (SIMULATED)")
    console.print(result)

# ---------------- MAIN ----------------
def main():
    disclaimer()
    banner()
    system_status()

    while True:
        choice = main_menu()
        if choice == "1":
            sub = instagram_menu()
            if sub == "1":
                username = input("Target username or link › ")
                count = int(input("Number of simulated reports › "))
                reason = report_reason_menu()
                simulate_reporting(username, count, reason)
                input("\nPress ENTER to return to dashboard...")
                console.clear()
                banner()
                system_status()
        elif choice == "0":
            console.print("\n[red]Exiting BanInsta X...[/red]")
            break

if __name__ == "__main__":
    main()
