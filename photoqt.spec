# TODO:
# WITH_LIBVIPS (upstream off by default) (BR: glib2, vips, vips-cpp)
#
# Conditional build:
%bcond_with	gmagick		# GraphicsMagick instead of ImageMagick
%bcond_without	mpv		# video playback through libmpv
%bcond_without	resvg		# SVG rendering through resvg

%define	qt_ver	6.4
Summary:	Simple but powerful Qt-based image viewer
Summary(pl.UTF-8):	Prosta, ale mająca duże możliwości przeglądarka obrazków oparta na Qt
Name:		photoqt
Version:	5.4.1
Release:	2
License:	GPL v2+
Group:		X11/Applications
#Source0Download: http://photoqt.org/down/
Source0:	https://photoqt.org/downloads/source/%{name}-%{version}.tar.gz
# Source0-md5:	e4a21a840140fc66cfddd0c78a75c8fc
Patch0:		%{name}-extensions-libdir.patch
Patch1:		%{name}-requested-features.patch
Patch2:		%{name}-resvg-include.patch
Patch3:		resvg-pkgconfig.patch
URL:		https://photoqt.org/
BuildRequires:	DevIL-devel
%{?with_gmagick:BuildRequires:	GraphicsMagick-c++-devel}
%{!?with_gmagick:BuildRequires:	ImageMagick-c++-devel}
BuildRequires:	Qt6Concurrent-devel >= %{qt_ver}
BuildRequires:	Qt6Core-devel >= %{qt_ver}
BuildRequires:	Qt6DBus-devel >= %{qt_ver}
BuildRequires:	Qt6Gui-devel >= %{qt_ver}
BuildRequires:	Qt6Multimedia-devel >= %{qt_ver}
BuildRequires:	Qt6PrintSupport-devel >= %{qt_ver}
BuildRequires:	Qt6Qml-devel >= %{qt_ver}
BuildRequires:	Qt6Quick-devel >= %{qt_ver}
BuildRequires:	Qt6Sql-devel >= %{qt_ver}
BuildRequires:	Qt6Svg-devel >= %{qt_ver}
BuildRequires:	Qt6Widgets-devel >= %{qt_ver}
BuildRequires:	Qt6Xml-devel >= %{qt_ver}
BuildRequires:	cmake >= 3.16
BuildRequires:	exiv2-devel >= 0.26
BuildRequires:	kf6-extra-cmake-modules
BuildRequires:	lcms2-devel
BuildRequires:	libarchive-devel
BuildRequires:	libraw-devel
BuildRequires:	libstdc++-devel >= 6:4.7
%{?with_mpv:BuildRequires:	mpv-client-devel}
BuildRequires:	openssl-devel
BuildRequires:	pkgconfig
BuildRequires:	poppler-qt6-devel
BuildRequires:	python3
BuildRequires:	python3-pychromecast
BuildRequires:	qt6-build >= %{qt_ver}
BuildRequires:	qt6-linguist >= %{qt_ver}
%{?with_resvg:BuildRequires:	resvg-devel}
BuildRequires:	rpmbuild(macros) >= 1.742
BuildRequires:	wayland-devel
BuildRequires:	yaml-cpp-devel
BuildRequires:	zxing-cpp-nu-devel
Requires(post,postun):	desktop-file-utils
Requires(post,postun):	gtk-update-icon-cache
# Chromecast helper scripts are run with "python" from PATH
Requires:	/usr/bin/python
Requires:	Qt6Core >= %{qt_ver}
Requires:	Qt6Gui >= %{qt_ver}
Requires:	Qt6Location >= %{qt_ver}
Requires:	Qt6MultimediaQuick >= %{qt_ver}
Requires:	Qt6Positioning >= %{qt_ver}
Requires:	Qt6Quick >= %{qt_ver}
Requires:	Qt6Quick3D >= %{qt_ver}
Requires:	Qt6Sql >= %{qt_ver}
Requires:	Qt6Sql-sqldriver-sqlite3 >= %{qt_ver}
Requires:	Qt6Svg >= %{qt_ver}
Requires:	Qt6Widgets >= %{qt_ver}
Requires:	hicolor-icon-theme
Requires:	python3-pychromecast
Suggests:	ffmpegthumbnailer
# psd and other imageformat plugins
Suggests:	kf6-kimageformats
Suggests:	xcftools
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Simple but powerful Qt-based image viewer.

%description -l pl.UTF-8
Prosta, ale mająca duże możliwości przeglądarka obrazków oparta na Qt.

%prep
%setup -q
%patch -P 0 -p1
%patch -P 1 -p1
%patch -P 2 -p1
%patch -P 3 -p1

%build
# upstream uses NDEBUG as its release switch: without it the build directory
# becomes the system extension dir and unverified extensions get loaded
CXXFLAGS="%{rpmcxxflags} -DNDEBUG"
%cmake -B build \
	-DWITH_CHROMECAST=ON \
	-DWITH_DEVIL=ON \
	-DWITH_EXIV2=ON \
	-DWITH_EXTENSIONS_SUPPORT=ON \
	%{cmake_on_off gmagick WITH_GRAPHICSMAGICK} \
	-DWITH_IMAGEMAGICK=%{!?with_gmagick:ON}%{?with_gmagick:OFF} \
	-DWITH_LCMS2=ON \
	-DWITH_LIBARCHIVE=ON \
	-DWITH_LIBRAW=ON \
	-DWITH_LOCATION=ON \
	-DWITH_PHOTOSPHERE=ON \
	-DWITH_POPPLER=ON \
	-DWITH_PUGIXML=OFF \
	-DWITH_QTPDF=OFF \
	%{cmake_on_off resvg WITH_RESVG} \
	-DWITH_VIDEO_QT=ON \
	%{cmake_on_off mpv WITH_VIDEO_MPV} \
	-DWITH_WAYLANDSPECIFIC=ON \
	-DWITH_ZXING=ON

%{__make} -C build

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%post
%update_desktop_database
%update_icon_cache hicolor

%postun
%update_desktop_database
%update_icon_cache hicolor

%files
%defattr(644,root,root,755)
%doc CHANGELOG README.md
%attr(755,root,root) %{_bindir}/photoqt
%{_datadir}/metainfo/org.photoqt.PhotoQt.metainfo.xml
%{_desktopdir}/org.photoqt.PhotoQt.desktop
%{_iconsdir}/hicolor/*x*/apps/org.photoqt.PhotoQt.png
