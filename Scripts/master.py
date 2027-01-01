import argparse, os, shutil, subprocess, sys, time, urllib.request
from pathlib import Path

apps = [
    "com.miui.analytics",
    "com.miui.msa.global",
    "com.miui.msa",
    "com.miui.systemAdSolution",
    "com.miui.bugreport",
    "com.miui.hybrid",
    "com.motorola.brapps",
    "com.motorola.demo",
    "com.motorola.help",
    "com.motorola.motocare",
    "com.motorola.gamemoe",
    "com.motorola.gametime",
    "com.motorola.actions",
    "com.motorola.moto",
    "com.samsung.sree",
    "com.samsung.kidsplay",
    "com.samsung.android.kidsinstaller",
    "com.samsung.android.homemade",
    "com.samsung.aasaservice",
    "com.samsung.android.app.updatecenter",
    "com.samsung.android.app.tips",
    "com.samsung.android.mapsagent",
    "com.samsung.android.bbc.bbcagent",
    "android.autoinstalls.config.samsung",
    "com.samsung.android.livestickers",
    "com.samsung.android.rubin.app",
    "com.samsung.android.sdm.config",
    "com.samsung.android.game.gametools",
    "com.samsung.android.game.gamehome",
    "com.samsung.android.game.gos",
    "com.samsung.gpuwatchapp",
    "com.sec.spp.push",
    "com.samsung.android.stickercenter",
    "com.sec.android.app.ve.vebgm",
    "com.sec.android.widgetapp.samsungapps",
    "com.audible.application",
    "com.sec.android.preloadinstaller",
    "com.sec.android.daemonapp",
    "com.google.android.music",
    "com.sec.android.app.popupcalculator",
    "com.microsoft.office.officehubrow",
    "com.samsung.android.galaxy",
    "com.sec.android.app.sbrowser",
    "com.samsung.android.dbsc",
    "com.samsung.android.email.provider",
    "com.aura.oobe.solutions",
    "com.goodfix.fingerprint.setting",
    "com.google.ambient.streaming",
    "com.google.android.accessibility.switchaccess",
    "com.google.android.adservices.api",
    "com.google.android.apps.docs",
    "com.google.android.apps.restore",
    "com.google.android.apps.tachyon",
    "com.google.android.apps.youtube.music",
    "com.google.android.federatedcompute",
    "com.google.android.feedback",
    "com.google.android.gms.location.history",
    "com.google.android.keep",
    "com.google.android.ondevicepersonalization.services",
    "com.google.android.onetimeinitializer",
    "com.google.android.videos",
    "com.google.mainline.adservices",
    "com.nothing.agreement",
    "com.nt.diagswitch",
    "com.google.android.odad",
    "com.microsoft.appmanager",
    "com.samsung.android.mdx",
    "com.microsoft.skydrive",
    "com.samsung.android.app.sketchbook",
    "com.samsung.android.beaconmanager",
    "com.samsung.android.app.omcagent",
    "com.samsung.android.app.reminder",
    "com.sec.android.app.billing",
    "com.samsung.android.app.spage",
    "com.google.android.game.gamehome",
    "com.samsung.android.aremoji",
    "com.sec.android.mimage.avatarstickers",
    "io.chaldeaprjkt.gamespace",
    "com.google.android.apps.betterbug",
    "com.google.android.safetycore",
    "com.google.android.contactkeys",
    "com.fitbit.FitbitMobile",
    "com.google.android.apps.adm",
    "com.google.ar.core",
    "com.google.android.apps.tips",
    "com.google.android.apps.chromecast.app",
    "com.google.android.apps.subscriptions.red",
    "com.google.android.apps.magazines",
    "com.google.android.apps.docs.editors.docs",
    "com.google.android.apps.work.cloudpc",
    "com.google.android.marvin.talkback",
    "com.google.android.apps.emojiwallpaper",
    "com.google.android.apps.aiwallpapers",
    "com.google.android.apps.carrier.log",
    "com.google.android.apps.pixel.familyspace",
    "com.google.android.apps.pixel.creativeassistant",
    "com.google.android.apps.pixel.relationships",
    "com.google.android.apps.pixel.support",
    "com.android.adservices.api",
]
gFULL = [
    "com.android.vending",
    "com.google.android.gms",
    "com.google.android.apps.messaging",
    "com.google.android.contacts",
    "com.google.android.dialer",
    "com.google.android.googlequicksearchbox",
    "com.google.android.apps.photos",
    "com.google.android.apps.nbu.files",
    "com.google.android.calendar",
    "com.google.android.gm",
    "com.google.android.apps.maps",
    "com.google.android.apps.searchlite",
    "com.google.android.apps.mapslite",
    "com.android.chrome",
    "com.chrome.canary",
    "com.chrome.dev",
    "com.google.android.youtube",
]

def clear():
    print("\033[2J\033[3J\033[1;1H")


clear()

print("""
 █████╗ ███╗   ██╗██████╗ ██████╗  ██████╗ ██╗██████╗
██╔══██╗████╗  ██║██╔══██╗██╔══██╗██╔═══██╗██║██╔══██╗
███████║██╔██╗ ██║██║  ██║██████╔╝██║   ██║██║██║  ██║
██╔══██║██║╚██╗██║██║  ██║██╔══██╗██║   ██║██║██║  ██║
██║  ██║██║ ╚████║██████╔╝██║  ██║╚██████╔╝██║██████╔╝
╚═╝  ╚═╝╚═╝  ╚═══╝╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚═╝╚═════╝
""")


def main():
    parser = argparse.ArgumentParser(
        description="Multi-Device Tool For Debloating And Flashing",
        epilog="Example: python master.py --debloat --noroot --verbose",
    )

    main_group = parser.add_mutually_exclusive_group(required=True) 
    debloat_group = parser.add_mutually_exclusive_group()
    flash_group = parser.add_mutually_exclusive_group()

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Shows ALL Logs And Doesn't Clear The Terminal",
    )
    main_group.add_argument(
        "--debloat", action="store_true", help="Debloat An Android Device With ADB"
    )
    main_group.add_argument(
        "--flash",
        action="store_true",
        help="Flash Firmware (or ROMs) To An Android Device With Fastboot",
    )
    debloat_group.add_argument(
        "--root",
        action="store_true",
        help="Debloat An Android Device With Root Permissions, Deleting The App",
    )
    debloat_group.add_argument(
        "--noroot",
        action="store_true",
        help="Debloat An Android Device Without Root Access, Disables Apps",
    )

    flash_group.add_argument(
        "--full",
        action="store_true",
        help="Flashes ALL Firmware To An Android Device, Includes Bootloader Images",
    )
    flash_group.add_argument(
        "--logical",
        action="store_true",
        help="Flashes JUST Android Partitions To A Phone, Skipping Risky Bootloader Images",
    )

    args = parser.parse_args()

    if not args.debloat and not args.flash:
        parser.print_help()
        input("\n\033[31mClick Any Key To Exit")
        sys.exit(1)

    def verboseClear():
        if not args.verbose:
            clear()
        else:
            pass

    confirm_mapping = {
        "com.google.android.apps.walletnfcrel": "the Google Wallet",
        "com.chiller3.bcr": "Basic Call Recorder",
        "com.google.android.apps.safetyhub": "Safetyhub",
        "io.chaldeaprjkt.gamespace": "the Gamespace app",
        "uk.akane.accord": "the Accord music player",
        "com.google.android.apps.photos": "Google Photos",
        "com.google.android.apps.nbu.files": "Files by Google",
        "com.google.android.calendar": "Google Calendar",
        "com.google.android.gm": "Gmail",
        "com.google.android.apps.maps": "Google Maps",
        "com.google.android.apps.searchlite": "Google Lite",
        "com.google.android.apps.mapslite": "Maps Lite",
        "com.android.chrome": "the Google Chrome App",
        "com.chrome.beta": "the Google Chrome Beta App",
        "com.chrome.canary": "the Google Chrome Canary App",
        "com.chrome.dev": "the Google Chrome Developer App",
        "com.google.android.youtube": "Youtube",
        "com.google.android.googlequicksearchbox": "Google Search App",
        "com.google.android.apps.bard": "the Google Gemini App",
        "com.google.android.apps.messaging": "the Google Messages App",
        "com.google.android.dialer": "the Google Phone App",
        "com.google.android.contacts": "the Google Contacts App",
        "com.google.android.calculator": "the Google Calculator App",
        "com.google.android.apps.wear.companion": "the Google Pixel Watch App",
        "com.google.android.apps.translate": "Google Translate",
        "com.android.contacts": "the Android Contacts App",
        "com.android.dialer": "the Android Dialer App",
        "com.lineageos.aperture": "the LineageOS camera app",
        "com.android.messaging": "the Android messaging app",
        "com.android.deskclock": "the Android clock app",
        "org.lineageos.audiofx": "AudioFX",
        "com.android.calculator2": "the Android Calculator",
        "org.lineageos.jelly": "the LineageOS Browser",
        "org.lineageos.etar": "the LineageOS Calendar App",
        "org.lineageos.glimpse": "the LineageOS gallery app",
        "org.lineageos.twelve": "the LineageOS Music Player App",
        "org.lineageos.recorder": "the LineageOS Audio Recorder App",
        "com.google.android.apps.recorder": "Google's Recorder App",
        "com.google.android.apps.pixel.nowplaying": "Google's Now Playing App",
        "com.google.android.play.games": "Google Play Games App",
        "com.facebook.katana": "Facebook",
        "com.samsung.android.oneconnect": "Samsung SmartThings",
        "com.sec.android.easyMover": "Samsung Smart Switch",
        "com.samsung.android.bixby.agent": "Samsung Bixby",
        "com.linkedin.android": "LinkedIn",
        "com.microsoft.office.outlook": "Microsoft Outlook",
        "com.sec.android.app.samsungapps": "the Galaxy Store (required for Samsung Pay to work)",
        "com.samsung.android.scloud": "Samsung Cloud",
        ("com.sec.android.app.kidshome", "com.samsung.android.kidsinstaller"): "The Samsung Kid's app (child lockdown mode)",
        ("com.samsung.android.samsungpass", "com.samsung.android.samsungpassautofill"): "Samsung's Password Manager (remove if you use something else)",

    }

    def confirm_choice():
        for package_group, display_name in confirm_mapping.items():
            packages = (package_group,) if isinstance(package_group, str) else package_group
            matching_packages = [
                package for package in packages
                if package in installed_apps
            ]
            if not matching_packages:
                continue
            confirm = input(f"Remove\033[33m {display_name}? \033[97m(y/N)\n")
            if confirm.lower() != "y":
                verboseClear()
            else:
                for package in matching_packages:
                    if args.noroot:
                        if args.verbose:
                            subprocess.run(
                                [
                                    "adb",
                                    "-s",
                                    deviceChoice,
                                    "shell",
                                    "pm",
                                    "disable-user",
                                    "--user",
                                    "0",
                                    package,
                                ]
                            )
                        else:
                            print("\n\033[96mRemoving:" f"\033[97m {package}")
                            subprocess.run(
                                [
                                    "adb",
                                    "-s",
                                    deviceChoice,
                                    "shell",
                                    "pm",
                                    "disable-user",
                                    "--user",
                                    "0",
                                    package,
                                ],
                                stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL,
                            )
                            clear()
                    if args.root:
                        if args.verbose:
                            subprocess.run(
                                [
                                    "adb",
                                    "-s",
                                    deviceChoice,
                                    "shell",
                                    "su",
                                    "-c",
                                    "pm",
                                    "uninstall",
                                    "--user",
                                    "0",
                                    package,
                                ]
                            )
                        else:
                            print("\n\033[96mRemoving:" f"\033[97m {package}")
                            subprocess.run(
                                [
                                    "adb",
                                    "-s",
                                    deviceChoice,
                                    "shell",
                                    "su",
                                    "-c",
                                    "pm",
                                    "uninstall",
                                    "--user",
                                    "0",
                                    package,
                                ],
                                stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL,
                            )
                            clear()
    adbPath = shutil.which("adb")
    if args.debloat:
        print("\nDebloating Device!")
        if adbPath:
            print(f"\nADB Found At: {adbPath}")
        else:
            print("\n\033[31mADB Not Found, It May Not Be Installed Or In Your Path!\n")
            print("\033[97mYou can install ADB via the following methods:\n")
            print("-" "\033[97m " "\033[93mWindows:" "\033[97m winget install Google.PlatformTools")
            print("- \033[97m\033[93mmacOS:\033[97m /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install.sh)\" && brew install android-platform-tools")
            print("-" "\033[97m " "\033[93mDebian:" "\033[97m sudo apt install adb")
            print("-" "\033[97m " "\033[93mArch Linux:" "\033[97m sudo pacman -S android-tools")
            print("-" "\033[97m " "\033[93mFedora Linux:" "\033[97m sudo dnf install android-tools")
            input("Continue to exit!\n")
            sys.exit(1)
        result = subprocess.run(
            [
                "adb",
                "devices",
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        if "device" not in result.stdout.split():
            if "Webcam" in result.stdout:
                pass
            else:
                input("\n\033[31mNo Device! Click to continue!\n")
                sys.exit(1)
        if "unauthorized" in result.stdout:
            input("\n\033[31mDevice Not Authorized! Click to continue!\n")
            sys.exit(1)
        if not "device" in result.stdout:
            input("\n\033[31mADB Unable To Run! Click to continue!\n")
            sys.exit(1)
        if "device" in result.stdout.split():
            subprocess.run(
                [
                    "adb",
                    "devices",
                ],
            )
            deviceChoice = input("Enter your device serial: ").strip()
            result = subprocess.run(
                ["adb", "-s", deviceChoice, "shell", "pm", "list", "packages", "-e"],
                capture_output=True, text=True
            )
            installed_apps = [
                line.replace("package:", "").strip() for line in result.stdout.splitlines()
            ]
        rootResult = subprocess.run(
            [
                "adb",
                "-s",
                deviceChoice,
                "shell",
                "su",
                "-c",
                "whoami",
            ],
            capture_output=True,
            text=True,
        )
        if args.root:
            if "root" in rootResult.stdout:
                verboseClear()
                for app in apps:
                    if app in installed_apps:
                        if args.verbose:
                            subprocess.run(
                                [
                                    "adb",
                                    "-s",
                                    deviceChoice,
                                    "shell",
                                    "su",
                                    "-c",
                                    "pm",
                                    "uninstall",
                                    "--user",
                                    "0",
                                    app,
                                ]
                            )
                        else:
                            print("\n\033[96mUninstalling:" f"\033[97m {app}")
                            subprocess.run(
                                [
                                    "adb",
                                    "-s",
                                    deviceChoice,
                                    "shell",
                                    "su",
                                    "-c",
                                    "pm",
                                    "uninstall",
                                    "--user",
                                    "0",
                                    app,
                                ],
                                stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL,
                            )
                    else:
                        pass
                verboseClear()

                confirm_choice()

                verboseClear()
                confirm = input(
                    "\nRemove The Important Google Apps? (Play Services and Play Store + apps that depend on them) (THIS WILL BREAK MANY APPS) (y/N)\n"
                )
                if confirm.lower() != "y":
                    verboseClear()
                if confirm.lower() == "y":
                    verboseClear()
                    for app in gFULL:
                        if app in installed_apps:
                            if args.verbose:
                                subprocess.run(
                                    [
                                        "adb",
                                        "-s",
                                        deviceChoice,
                                        "shell",
                                        "su",
                                        "-c",
                                        "pm",
                                        "uninstall",
                                        "--user",
                                        "0",
                                        app,
                                    ]
                                )
                            else:
                                print("\n\033[96mUninstalling:" f"\033[97m {app}")
                                subprocess.run(
                                    [
                                        "adb",
                                        "-s",
                                        deviceChoice,
                                        "shell",
                                        "su",
                                        "-c",
                                        "pm",
                                        "uninstall",
                                        "--user",
                                        "0",
                                        app,
                                    ],
                                    stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL,
                                )
                verboseClear()
            elif not "root" in rootResult.stdout:
                input("\n\033[31m❌ Root not detected! Please click to continue! ❌  ")
                sys.exit(1)

        if args.noroot:
            verboseClear()
            for app in apps:
                if app in installed_apps:
                    if args.verbose:
                        subprocess.run(
                            [
                                "adb",
                                "-s",
                                deviceChoice,
                                "shell",
                                "pm",
                                "disable-user",
                                "--user",
                                "0",
                                app,
                            ],
                        )
                    else:
                        print("\n\033[96mDisabling:" f"\033[97m {app}")
                        subprocess.run(
                            [
                                "adb",
                                "-s",
                                deviceChoice,
                                "shell",
                                "pm",
                                "disable-user",
                                "--user",
                                "0",
                                app,
                            ],
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL,
                        )

            confirm_choice()

        keepGoing = input("Would you like to choose some apps to grab from the web and install, or just stop here? (Y/n)\n")
        if keepGoing.lower() in ("y", "", "yes", "ye", "yy", "yeah"):
            if os.name == "nt":
                pingCheck = subprocess.run(
                        [
                            "ping",
                            "1.1.1.1"
                            ],
                        capture_output=True,
                        text=True,
                )
                if pingCheck.returncode != 0:
                    input("\033[31mYou have no internet, click to exit!\n")
                    sys.exit(1)
                else:
                    pass
            else:
                pingCheck = subprocess.run(
                        [
                            "ping",
                            "-c",
                            "1",
                            "1.1.1.1"
                        ],
                        capture_output=True,
                        text=True,
                )
                if pingCheck.returncode != 0:
                    input("\033[31mYou have no internet, click to exit!\n")
                    sys.exit(1)
                else:
                    pass
        else:
            sys.exit(0)
        folder = "APK-Holding"
        if os.path.isdir(folder):
            shutil.rmtree("./APK-Holding")
        else:
            pass
        dir = os.getcwd()
        print(f"\nYou Are In {dir}, Making An APK Folder And Moving Into It.")
        os.mkdir("APK-Holding")
        os.chdir("APK-Holding")
        cdir = os.getcwd()
        print(f"\nYou Are In {cdir}")
        time.sleep(2)
        verboseClear()
        import json
        app_mapping = {
            "moe.rukamori.archivetune": "ArchiveTune",
            "org.localsend.localsend_app": "Localsend",
            "com.topjohnwu.magisk": "Magisk",
            "com.looker.droidify": "Droid-ify",
            "sh.haven.app": "Haven SSH Client",
        }

        def applist():
            print("\nApplications Installed:")
            result = subprocess.run(
                [
                    "adb",
                    "-s",
                    deviceChoice,
                    "shell",
                    "pm",
                    "list",
                    "packages",
                ],
                capture_output=True,
                text=True,
            )
            installed_apps_str = result.stdout
            for package, display_name in app_mapping.items():
                if package in installed_apps_str:
                    print(f"{display_name} -- \033[33m{package}\033[97m")

        applist()
        confirm = input(
            "\n\nInstall Droidify? It Is An Open Source App That Is Basically Just A Pretty F-Droid With More Sources. (Y/n)\n"
        )
        if confirm.lower() in ("n", "no", "nah", "nope", "nn", "noo"):
            verboseClear()
        elif confirm.lower() in ("y", "yes", "ye", "yeah", "", "yess", "yy", "ys"):
            verboseClear()
            print("\n\033[36mGrabbing Droidify APK From Web!")
            api_url = "https://api.github.com/repos/Droid-ify/client/releases/latest"
            with urllib.request.urlopen(api_url) as response:
                release = json.load(response)

            apk_url = next(
                    asset["browser_download_url"]
                    for asset in release["assets"]
                    if asset["name"].endswith(".apk")
            )
            file = "Droidify.apk"
            urllib.request.urlretrieve(apk_url, file)

            print("\n\033[93mInstalling" "\033[97m Droidify!")
            if args.verbose:
                subprocess.run(
                    [
                        "adb",
                        "-s",
                        deviceChoice,
                        "install",
                        "-r",
                        "Droidify.apk"
                    ],
                )
            else:
                subprocess.run(
                    [
                        "adb",
                        "-s",
                        deviceChoice,
                        "install",
                        "-r",
                        "Droidify.apk"
                    ],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
            verboseClear()

        applist()
        confirm = input(
            "\n\nInstall Haven SSH Client? It's a beautiful SSH client for Android, great for when you just want to quickly log in to your server! (Y/n)\n"
        )
        if confirm.lower() in ("n", "no", "nah", "nope", "nn", "noo"):
            verboseClear()
        elif confirm.lower() in ("y", "yes", "ye", "yeah", "", "yess", "yy", "ys"):
            verboseClear()
            print("\n\033[36mGrabbing Haven APK From Web!")
            api_url = "https://api.github.com/repos/GlassHaven/Haven/releases/latest"
            with urllib.request.urlopen(api_url) as response:
                release = json.load(response)

            apk_url = next(
                    asset["browser_download_url"]
                    for asset in release["assets"]
                    if asset["name"].endswith("-arm64-release.apk")
            )
            file = "Haven.apk"
            urllib.request.urlretrieve(apk_url, file)

            print("\n\033[93mInstalling" "\033[97m Haven SSH!")
            if args.verbose:
                subprocess.run(
                    [
                        "adb",
                        "-s",
                        deviceChoice,
                        "install",
                        "-r",
                        "Haven.apk"
                    ],
                )
            else:
                subprocess.run(
                    [
                        "adb",
                        "-s",
                        deviceChoice,
                        "install",
                        "-r",
                        "Haven.apk"
                    ],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
            verboseClear()

        applist()
        confirm = input("\n\nInstall ArchiveTune? [Youtube Music Client] (Y/n)\n")
        if confirm.lower() in ("n", "no", "nah", "nope", "nn", "noo"):
            verboseClear()
        elif confirm.lower() in ("y", "yes", "ye", "yeah", "", "yess", "yy", "ys"):
            verboseClear()
            print("\n\033[36mGrabbing ArchiveTune APK From Web!")
            api_url = "https://api.github.com/repos/rukamori/ArchiveTune/releases/latest"
            with urllib.request.urlopen(api_url) as response:
                release = json.load(response)

            apk_url = next(
                    asset["browser_download_url"]
                    for asset in release["assets"]
                    if asset["name"].endswith("gms-mobile-arm64-release.apk")
            )
            file_name = "ArchiveTune.apk"
            urllib.request.urlretrieve(apk_url, file_name)

            print("\n\033[93mInstalling" "\033[97m ArchiveTune!")
            if args.verbose:
                subprocess.run(
                    [
                        "adb",
                        "-s",
                        deviceChoice,
                        "install",
                        "-r",
                        "ArchiveTune.apk"
                    ],
                )
            else:
                subprocess.run(
                    [
                        "adb",
                        "-s",
                        deviceChoice,
                        "install",
                        "-r",
                        "ArchiveTune.apk"
                    ],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
            verboseClear()

        applist()
        confirm = input(
            "\n\nInstall Localsend? [Basically Open Source Android AirDrop] (Y/n)\n"
        )
        if confirm.lower() in ("n", "no", "nah", "nope", "nn", "noo"):
            verboseClear()
        elif confirm.lower() in ("y", "yes", "ye", "yeah", "", "yess", "yy", "ys"):
            verboseClear()
            print("\n\033[36mGrabbing Localsend APK From Web!")
            api_url = "https://api.github.com/repos/localsend/localsend/releases/latest"
            with urllib.request.urlopen(api_url) as response:
                release = json.load(response)
            apk_url = next(
                    asset["browser_download_url"]
                    for asset in release["assets"]
                    if asset["name"].endswith("-android-arm64v8.apk")
            )
            file = "Localsend.apk"
            urllib.request.urlretrieve(apk_url, file)

            print("\n\033[93mInstalling" "\033[97m Localsend!")
            if args.verbose:
                subprocess.run(
                    [
                        "adb",
                        "-s",
                        deviceChoice,
                        "install",
                        "-r",
                        "Localsend.apk"
                    ],
                )
            else:
                subprocess.run(
                    [
                        "adb",
                        "-s",
                        deviceChoice,
                        "install",
                        "-r",
                        "Localsend.apk"
                    ],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                verboseClear()

        if rootResult.stdout.strip() != "root":
            applist()
            confirm = input(
                "\n\nInstall Magisk? (For Rooting, If You Don't Have OEM Unlocking, Don't Even Bother. (Y/n)\n"
            )
            if confirm.lower() in ("n", "no", "nah", "nope", "nn", "noo"):
                verboseClear()
            elif confirm.lower() in ("y", "yes", "ye", "yeah", "", "yess", "yy", "ys"):
                verboseClear()
                print("\n\033[36mGrabbing Magisk APK From Web!")
                api_url = "https://api.github.com/repos/topjohnwu/Magisk/releases/latest"
                with urllib.request.urlopen(api_url) as response:
                    release = json.load(response)
                apk_url = next(
                        asset["browser_download_url"]
                        for asset in release["assets"]
                        if asset["name"].startswith("Magisk-v") and asset["name"].endswith(".apk")
                )
                file = "Magisk.apk"
                urllib.request.urlretrieve(apk_url, file)

                print("\n\033[93mInstalling" "\033[97m Magisk!")
                if args.verbose:
                    subprocess.run(
                        [
                            "adb",
                            "-s",
                            deviceChoice,
                            "install",
                            "-r",
                            "Magisk.apk"
                        ],
                    )
                else:
                    print()
                    subprocess.run(
                        [
                            "adb",
                            "-s",
                            deviceChoice,
                            "install",
                            "-r",
                            "Magisk.apk"
                        ],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
                    verboseClear()
        elif "root" in rootResult.stdout:
            applist()
            confirm = input(
                "\n\nInstall Bind Hosts? (An app you can use with root to disable ads at the system level while freeing up your private DNS settings. (Y/n)\n"
            )
            if confirm.lower() in ("n", "no", "nah", "nope", "nn", "noo"):
                verboseClear()
            elif confirm.lower() in ("y", "yes", "ye", "yeah", "", "yess", "yy", "ys"):
                verboseClear()
                print("\n\033[36mGrabbing Bind Hosts Zip From Web!")
                api_url = "https://api.github.com/repos/bindhosts/bindhosts/releases/latest"
                with urllib.request.urlopen(api_url) as response:
                    release = json.load(response)

                zip_url = next(
                        asset["browser_download_url"]
                        for asset in release["assets"]
                        if asset["name"].endswith("hosts.zip")
                )
                filename = "bindHosts.zip"
                urllib.request.urlretrieve(zip_url, filename)
                bindCheck = subprocess.run(
                        [
                            "adb",
                            "-s",
                            deviceChoice,
                            "shell",
                            "ls",
                            "/sdcard",
                        ],
                        capture_output=True,
                        text=True,
                    )
                if "bindHosts.zip" in bindCheck.stdout:
                    subprocess.run(["adb", "-s", deviceChoice, "shell", "rm", "/sdcard/bindHosts.zip"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                else:
                    pass
                if args.verbose:
                    subprocess.run(
                        [
                            "adb",
                            "-s",
                            deviceChoice,
                            "push",
                            "./bindHosts.zip",
                            "/sdcard/"
                        ],
                    )
                else:
                    subprocess.run(
                        [
                            "adb",
                            "-s",
                            deviceChoice,
                            "push",
                            "./bindHosts.zip",
                            "/sdcard/",
                        ],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
                newBindCheck = subprocess.run(
                    [
                        "adb",
                        "-s",
                        deviceChoice,
                        "shell",
                        "ls",
                        "/sdcard",
                    ],
                    capture_output=True,
                    text=True,
                )
                applist()
                if "bindHosts.zip" in newBindCheck.stdout:
                    print("Bind Hosts -- /sdcard/bindHosts.zip\n")
                input(
                    "You'll have to flash this as a zip through Magisk (or your preferred root manager), it isn't a standalone APK. Click to continue!\n"
                )
                magiskCheck = subprocess.run(
                    [
                        "adb",
                        "-s",
                        deviceChoice,
                        "shell",
                        "pm",
                        "list",
                        "packages",
                    ],
                    capture_output=True,
                    text=True,
                )
                if "package:com.topjohnwu.magisk" in magiskCheck.stdout:
                    confirm = input("Open Magisk app? (Y/n)\n")
                    if confirm.lower() in ("n", "no", "nah", "nope", "nn", "noo"):
                        pass
                    elif confirm.lower() in ("y", "yes", "ye", "yeah", "", "yess", "yy", "ys"):
                        subprocess.run(
                            [
                                "adb",
                                "-s",
                                deviceChoice,
                                "shell",
                                "am",
                                "start",
                                "-n",
                                "com.topjohnwu.magisk/.ui.MainActivity",
                            ],
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL,
                        )
                    verboseClear()
                else:
                    verboseClear()

        os.chdir("../")
        shutil.rmtree("./APK-Holding")

    if args.flash:
        if adbPath:
            print(f"\nADB Found At: {adbPath}")
        else:
            print("\nADB Not Found, It May Not Be Installed Or In Your Path!\n")
            print("\033[97mYou can install ADB via the following methods:\n")
            print("-" "\033[97m " "\033[93mWindows:" "\033[97m winget install Google.PlatformTools")
            print("- \033[97m\033[93mmacOS:\033[97m /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install.sh)\" && brew install android-platform-tools")
            print("-" "\033[97m " "\033[93mDebian:" "\033[97m sudo apt install adb")
            print("-" "\033[97m " "\033[93mArch Linux:" "\033[97m sudo pacman -S android-tools")
            print("-" "\033[97m " "\033[93mFedora Linux:" "\033[97m sudo dnf install android-tools")
            input("Continue to exit!\n")
            sys.exit(1)
        fastbootPath = shutil.which("fastboot")
        if fastbootPath:
            print(f"\nFastboot Found At: {fastbootPath}")
        else:
            print("\nFastboot Not Found, It May Not Be Installed Or In Your Path!\n")
            print("\033[97mYou can install ADB via the following methods:\n")
            print("-" "\033[97m " "\033[93mWindows:" "\033[97m winget install Google.PlatformTools")
            print("- \033[97m\033[93mmacOS:\033[97m /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install.sh)\" && brew install android-platform-tools")
            print("-" "\033[97m " "\033[93mDebian:" "\033[97m sudo apt install fastboot")
            print("-" "\033[97m " "\033[93mArch Linux:" "\033[97m sudo pacman -S android-tools")
            print("-" "\033[97m " "\033[93mFedora Linux:" "\033[97m sudo dnf install android-tools")
            input("Continue to exit!\n")
            sys.exit(1)
        adbd = subprocess.run(
            [
                "adb",
                "devices",
            ],
            capture_output=True,
            text=True,
        )
        if "device" in adbd.stdout.split():
            subprocess.run(["adb", "devices"])
            devChoice = input("Please type in your serial number to continue! Press enter when ready! (example: YXEK89HD)\n")
            subprocess.run(
                [
                    "adb",
                    "-s",
                    devChoice,
                    "shell",
                    "reboot",
                    "bootloader",
                ],
            )
        elif "unauthorized" in adbd.stdout.split():
            input("Your device is unathorized, authorize it first!!\n")
            sys.exit(1)
        else:
            fastbootd = subprocess.run(
                [
                    "fastboot",
                    "devices",
                ],
                capture_output=True,
                text=True,
            )
            if "fastboot" in fastbootd.stdout.split():
                subprocess.run(["fastboot", "devices"])
                devChoice = input("Please type in your serial number to continue! Press enter when ready! (example: YXEK89HD)\n")
                subprocess.run(["fastboot", "-s", devChoice, "reboot", "bootloader"])
            elif "fastbootd" in fastboot.stdout:
                input("Reboot your device to regular bootloader fastboot!\n")
                sys.exit(1)
            else:
                input("Device not found!\n")
                sys.exit(1)
        blUnlock = subprocess.run(
            [
                "fastboot",
                "-s",
                devChoice,
                "getvar",
                "all",
            ],
            capture_output=True,
            text=True,
        )
        if "(bootloader) unlocked:yes" in blUnlock.stderr:
            pass
        else:
            input("Your device's bootloader is not unlocked! Please enter to exit.\n")
            sys.exit(1)
        if args.verbose:
            subprocess.run(["fastboot", "-s", devChoice, "--set-active=a"])
        else:
            subprocess.run(["fastboot", "-s", devChoice, "--set-active=a"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if args.full:
            images = [
                "boot",
                "abl",
                "xbl",
                "aop",
                "aop_config",
                "featenabler",
                "bluetooth",
                "modem",
                "cpucp",
                "cpucp_dtb",
                "devcfg",
                "init_boot",
                "vendor_boot",
                "recovery",
                "vbmeta",
                "vbmeta_vendor",
                "vbmeta_system",
                "xbl_ramdump",
                "xbl_config",
                "dsp",
                "dtbo",
                "keymaster",
                "imagefv",
                "tz",
                "shrm",
                "pvmfw",
                "hyp",
                "uefi",
                "uefisecapp",
                "qupfw",
                "bootloader",
                "radio",
                "bl1",
                "bl2",
                "bl31",
                "gsa",
                "ldfw",
                "pbl",
                "tzsw",
                "multiimgoem",
                "vendor_kernel_boot",
            ]
            for part in images:
                filePath = Path(f"{part}.img")
                if args.verbose:
                    if filePath.is_file():
                        subprocess.run(["fastboot", "-s", devChoice, "flash", part, filePath])
                    else:
                        pass
                else:
                    if filePath.is_file():
                        print("\n\033[92mFlashing" f"\033[97m {part}.img")
                        subprocess.run(["fastboot", "-s", devChoice, "flash", part, filePath], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    else:
                        pass
            time.sleep(2)
            verboseClear()
            if args.verbose:
                subprocess.run(["fastboot", "-s", devChoice, "reboot", "fastboot"])
            else:
                print("Rebooting to Fastbootd!\n")
                subprocess.run(["fastboot", "-s", devChoice, "reboot", "fastboot"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            for _ in range(60):
                check = subprocess.run(["fastboot", "devices"], capture_output=True, text=True)
                if "fastboot" in check.stdout:
                    break
                time.sleep(1)
            logicals_full = [
                "product",
                "vendor",
                "vendor_dlkm",
                "system_ext",
                "system_dlkm",
                "system",
                "odm",
                "vendor_kernel_boot",
            ]
            for log in logicals_full:
                filePath = Path(f"{log}.img")
                if args.verbose:
                    if filePath.is_file():
                        subprocess.run(["fastboot", "-s", devChoice, "flash", log, filePath])
                    else:
                        pass
                else:
                    if filePath.is_file():
                        print("\n\033[92mFlashing" f"\033[97m {log}.img")
                        subprocess.run(["fastboot", "-s", devChoice, "flash", log, filePath], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    else:
                        pass
        if args.logical:
            if args.verbose:
                subprocess.run(["fastboot", "-s", devChoice, "reboot", "fastboot"])
            else:
                print("Rebooting to Fastbootd!\n")
                subprocess.run(["fastboot", "-s", devChoice, "reboot", "fastboot"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            images = [
                "boot",
                "dtbo",
                "vendor_boot",
                "recovery",
                "init_boot",
                "vbmeta",
                "vbmeta_vendor",
                "vbmeta_system",
                "system",
                "product",
                "vendor",
                "vendor_dlkm",
                "system_ext",
                "system_dlkm",
                "odm",
                "vendor_kernel_boot",
            ]
            for part in images:
                filePath = Path(f"{part}.img")
                if args.verbose:
                    if filePath.is_file():
                        subprocess.run(
                            [
                                "fastboot",
                                "-s",
                                devChoice,
                                "flash",
                                part,
                                filePath,
                            ],
                        )
                    else:
                        pass
                else:
                    if filePath.is_file():
                        print("\n\033[92mFlashing" f"\033[97m {part}.img")
                        subprocess.run(["fastboot", "-s", devChoice, "flash", part, filePath], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    else:
                        pass
        time.sleep(2)
if __name__ == "__main__":
    main()

