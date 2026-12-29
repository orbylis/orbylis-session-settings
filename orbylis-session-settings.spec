
%global debug_package %{nil}
Name:           orbylis-session-settings
Version:        27.0
Release:        %autorelease -b 14
Summary:        Login session of Orbylis Desktop
License:        GPL-2.0-or-later
URL:            https://github.com/orbylis/orbylis-session-settings
# This spec lives in the source repository; the archive is "git archive" of the released commit
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  xorg-x11-server-Xvfb
BuildRequires:  dbus-daemon
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  sassc
BuildRequires:  git
BuildRequires:  pkgconfig(gnome-settings-daemon)
BuildRequires:  pkgconfig(systemd)
BuildRequires:  gnome-settings-daemon
Requires:       gnome-session
# Not gnome-session-wayland-session: it only ships gnome.desktop and requires gnome-shell (-> gdm, gnome-tour).
# Xwayland is kept so X11 applications (Flatpak, Wine/Proton, Electron) still run in the Wayland session.
Requires:       xorg-x11-server-Xwayland
Requires:       gnome-settings-daemon

%description
The Orbylis Desktop session: what the login screen starts, and the session's
default apps and settings.

It originated at elementary OS (https://github.com/elementary/session-settings)
and is now maintained by Orbylis Desktop.

%prep
%autosetup

%build
%meson 
%meson_build

%install
%meson_install

%check
# as the repositories' CI runs them: a virtual X display, no accessibility bus, software rendering
export LANG=C.UTF-8 NO_AT_BRIDGE=1 GTK_A11Y=none GSK_RENDERER=cairo GSETTINGS_BACKEND=memory GDK_BACKEND=x11
export XDG_RUNTIME_DIR="$(mktemp -d)"
xvfb-run -a -s '-screen 0 1280x800x24' dbus-run-session -- meson test -C %{_vpath_builddir} --print-errorlogs --timeout-multiplier 3

%files
%license LICENSE
%config(noreplace) %{_sysconfdir}/xdg/autostart/orbylis-web-defaults.desktop
%{_bindir}/pantheon-wayland-session
%{_userunitdir}/gnome-session@pantheon-wayland.target.d/
%{_libexecdir}/orbylis-web-defaults
%{_datadir}/applications/pantheon-intentapps.list
%{_datadir}/applications/pantheon-mimeapps.list
%{_datadir}/gnome-session/
%{_datadir}/wayland-sessions/pantheon-wayland.desktop

%changelog
%autochangelog
