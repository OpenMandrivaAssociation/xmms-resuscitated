# NOTE: Optional meson dependencies not required by default: libarchive

Name:		xmms-resuscitated
Version:	13
Release:	1
Summary:	Music player with Winamp-compatible skinning
Group:		Sound
License:	GPL-2.0-only
URL:		https://gitlab.com/cschalle/xmms-resuscitated
Source0:	https://gitlab.com/cschalle/xmms-resuscitated/-/archive/build-%{version}/xmms-resuscitated-build-%{version}.tar.bz2
BuildRequires:	meson
BuildRequires:	ninja
BuildRequires:	pkgconfig(gtk4)
BuildRequires:	pkgconfig(gstreamer-1.0)
BuildRequires:	pkgconfig(libsoup-3.0)
BuildRequires:	pkgconfig(json-glib-1.0)
BuildRequires:	desktop-file-utils
Requires:	gstreamer1.0-plugins-base
Requires:	gstreamer1.0-plugins-good

%description
XMMS Resuscitated is a modernized version of the classic X Multimedia System
music player. It supports Winamp-compatible skins for a fully customizable
user interface and uses GStreamer for audio playback, supporting a wide range
of audio formats.

%prep
%autosetup -p1 -n %{name}-build-%{version}

%build
%meson
%meson_build

%install
%meson_install

%files
%license COPYING
%doc AUTHORS README README.md
%{_bindir}/xmms
%{_datadir}/applications/*.desktop
%{_datadir}/metainfo/*.xml
%{_iconsdir}/hicolor/*/apps/org.xmms.Resuscitated.svg
%{_mandir}/man1/xmms.1*
