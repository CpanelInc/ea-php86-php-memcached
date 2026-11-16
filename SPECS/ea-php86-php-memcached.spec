%global scl_version ea-php86
%global ext_prefix opt/cpanel/%{scl_version}/root
%global ext_dir usr/%{_lib}/php/modules
%global conf_dir etc/php.d

Name: %{scl_version}-php-memcached
Version: 3.4.0
Summary: php-memcached extension for %{scl_version}
%define release_prefix 1
Release: %{release_prefix}%{?dist}.cpanel
License: MIT
Group: Programming/Languages
URL: https://pecl.php.net/package/memcached
Source: v%{version}.tar.gz
Source1: memcached.ini

# TODO REMOVE: PHP 8.6 build fix backported from upstream commit 3c73b4f
#   (https://github.com/php-memcached-dev/php-memcached/pull/580), unreleased as of 3.4.0.
#   When updating to a release that contains it (3.4.1 or later), delete this Patch0 line,
#   the matching patch line in the prep section, and SOURCES/0001-Fix-build-on-PHP-8.6.patch.
Patch0: 0001-Fix-build-on-PHP-8.6.patch

# should be no requires for building this package
#Requires: memcached
Requires: ea-libmemcached
BuildRequires: cyrus-sasl-devel
BuildRequires: autotools-latest-autoconf
BuildRequires: ea-libmemcached ea-libmemcached-devel
BuildRequires: %{scl_version}
Requires: %{scl_version}-php-common
Requires: %{scl_version}-php-cli

%description
This is the PECL memcached extension, using the libmemcached library to connect
to memcached servers.

%prep
%setup -n php-memcached-%{version}
# TODO REMOVE with Patch0 above once upstream releases the PHP 8.6 fix (3.4.1+)
# Keep the old patchN form below: debify (Ubuntu builds) does not recognize the "-P N" form
%patch0 -p1 -b .php86fix

%build
set -x

scl enable %{scl_version} phpize
scl enable %{scl_version} './configure --with-libmemcached-dir=/opt/cpanel/libmemcached --with-libdir=lib64'
make

%install
set -x

make install INSTALL_ROOT=%{buildroot}
install -m 755 -d %{buildroot}/%{ext_prefix}/%{conf_dir}
install -m 644 %{SOURCE1} %{buildroot}/%{ext_prefix}/%{conf_dir}/

%clean
%{__rm} -rf %{buildroot}

%files
/%{ext_prefix}/%{ext_dir}/memcached.so
%config /%{ext_prefix}/%{conf_dir}/memcached.ini

%changelog
* Mon Nov 16 2026 Julian Brown <julian.brown@webpros.com> - 3.4.0-1
- EA4-402: Build ea-php86-php-memcached
- EA4-402: Apply upstream PHP 8.6 build fix (php-memcached#580)
