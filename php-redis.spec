# Allow zend_* symbol references
%define _disable_ld_no_undefined 1

Name:		php-redis
Version:	6.3.0
Release:	1
Summary:	PHP extension for communicating with Redis
URL:		https://pecl.php.net/package/redis
Source0:	https://pecl.php.net/get/redis-%{version}.tgz
License:	PHP-3.01
Group:		Development/PHP
BuildRequires:	autoconf automake slibtool make
BuildRequires:	php-devel

Requires:	php

%description
The phpredis extension provides an API for communicating with the Redis
key-value store from PHP. It is required by grommunio-sync.

%prep
%autosetup -p1 -n redis-%{version}

%build
phpize
%configure --enable-redis=shared
%make_build LIBTOOL=slibtool

%install
%make_install LIBTOOL=slibtool INSTALL_ROOT=%{buildroot}
install -d %{buildroot}%{_sysconfdir}/php.d
cat >%{buildroot}%{_sysconfdir}/php.d/50_redis.ini <<'EOF'
extension=redis.so
EOF
# No other modules link against this
rm -rf %{buildroot}%{_includedir}

%files
%config(noreplace) %{_sysconfdir}/php.d/50_redis.ini
%{_libdir}/php/extensions/redis.so
%doc README.md CREDITS
