Name:           hmcl-stable
Version:        3.17.3
Release:        2%{?dist}
Summary:        A Minecraft Launcher which is multi-functional, cross-platform and popular.

Conflicts:      hmcl-beta
Provides:       hmcl = %{version}-%{release}

License:        GPL-3.0-only
URL:            https://github.com/HMCL-dev/HMCL
Source0:        https://github.com/HMCL-dev/HMCL/releases/download/v%{version}/HMCL-%{version}.jar
Source1:        https://raw.githubusercontent.com/HMCL-dev/HMCL/v%{version}/LICENSE
Source2:        https://raw.githubusercontent.com/HMCL-dev/HMCL/v%{version}/HMCL/src/main/resources/assets/img/icon.png
Source3:        https://raw.githubusercontent.com/HMCL-dev/HMCL/v%{version}/HMCL/src/main/resources/assets/img/icon@2x.png
Source4:        https://raw.githubusercontent.com/HMCL-dev/HMCL/v%{version}/HMCL/src/main/resources/assets/img/icon@4x.png
Source5:        https://raw.githubusercontent.com/HMCL-dev/HMCL/v%{version}/HMCL/src/main/resources/assets/img/icon@8x.png

# HMCL needs Java 17+ at runtime (its boot loader refuses to start on older
# Javas), so depend on the virtual java-headless capability instead of pinning
# a specific JDK major version; this also keeps builds working on older distros.
Requires:       java-headless
BuildRequires:  desktop-file-utils
BuildArch:      noarch

# %%_licensedir is defined on Fedora >= 35 / RHEL >= 9.2; provide a fallback.
%{!?_licensedir:%global _licensedir %{_datadir}/licenses}

%description
HMCL is an open-source, cross-platform Minecraft launcher that supports Mod Management, Game Customizing, ModLoader Installing (Forge, NeoForge, Cleanroom, Fabric, Legacy Fabric, Quilt, LiteLoader, and OptiFine), Modpack Creating, UI Customization, and more.

HMCL has amazing cross-platform capabilities. Not only does it run on different operating systems like Windows, Linux, macOS, and FreeBSD, but it also supports various CPU architectures such as x86, ARM, RISC-V, MIPS, and LoongArch. You can easily enjoy Minecraft across different platforms through HMCL.

%prep
# Sources are installed directly in %%install.

%build
# Nothing to build.

%install
install -Dm0644 %{SOURCE0} %{buildroot}%{_datadir}/%{name}/%{name}.jar
install -Dm0644 %{SOURCE1} %{buildroot}%{_licensedir}/%{name}/LICENSE
install -Dm0644 %{SOURCE2} %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/%{name}.png
install -Dm0644 %{SOURCE3} %{buildroot}%{_datadir}/icons/hicolor/64x64/apps/%{name}.png
install -Dm0644 %{SOURCE4} %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/%{name}.png
install -Dm0644 %{SOURCE5} %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/%{name}.png

install -Dm0755 /dev/stdin %{buildroot}%{_bindir}/%{name} <<"EOF"
#!/bin/sh
cd "$HOME" || exit 1

if [ -z "${HMCL_USER_HOME:-}" ]; then
    HMCL_USER_HOME="${XDG_DATA_HOME:-$HOME/.local/share}/hmcl"
    export HMCL_USER_HOME
fi

if [ -z "${HMCL_LOCAL_HOME:-}" ]; then
    HMCL_LOCAL_HOME="$HMCL_USER_HOME/local-stable"
    export HMCL_LOCAL_HOME
fi

if [ -z "${HMCL_DEPENDENCIES_DIR:-}" ]; then
    HMCL_DEPENDENCIES_DIR="$HMCL_USER_HOME/dependencies"
    export HMCL_DEPENDENCIES_DIR
fi

if ! command -v java >/dev/null 2>&1; then
    echo "%{name}: no java runtime found (Java 17+ required)" >&2
    exit 1
fi

exec java -jar %{_datadir}/%{name}/%{name}.jar "$@"
EOF

install -Dm0644 /dev/stdin %{buildroot}%{_datadir}/applications/%{name}.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=HMCL Stable
GenericName=Minecraft Launcher
Comment=Hello Minecraft! Launcher
Exec=%{name}
Icon=%{name}
Terminal=false
StartupNotify=false
Categories=Game;
Keywords=HMCL;Minecraft;Game;
EOF


%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop


%files
%license %{_licensedir}/%{name}/LICENSE
%{_bindir}/%{name}
%{_datadir}/%{name}/%{name}.jar
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*/apps/%{name}.png


%changelog
* Sun Nov 29 2026 OrzMiku <miku@ecy.pink> - 3.17.3-1
* Fri Nov 20 2026 OrzMiku <miku@ecy.pink> - 3.17.2-1
* Mon Oct 05 2026 OrzMiku <miku@ecy.pink> - 3.16.4-1
* Sat Aug 15 2026 OrzMiku <miku@ecy.pink> - 3.16.3-2
- Require java-headless instead of a pinned JDK (HMCL needs Java 17+).
- Validate the desktop file with desktop-file-validate.
- Fall back for %_licensedir and check for java in the launcher script.
* Sun Jul 26 2026 OrzMiku <miku@ecy.pink> - 3.16.3-1
* Thu Jul 16 2026 OrzMiku <miku@ecy.pink> - 3.16.2-1
* Sat Jul 11 2026 OrzMiku <miku@ecy.pink> - 3.15.3-1
* Thu Jul 02 2026 OrzMiku <miku@ecy.pink> - 3.15.2-2
- Update to 3.15.2.
- Add stable/beta package conflict and isolate stable runtime data.
* Fri Jun 19 2026 OrzMiku <miku@ecy.pink> - 3.15.1-4
- Initial package.
