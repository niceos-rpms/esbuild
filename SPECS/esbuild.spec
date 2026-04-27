%global import_path github.com/evanw/esbuild

Name:           esbuild
Version:        0.27.2
Release:        1%{?dist}
Summary:        Extremely fast JavaScript/CSS bundler and minifier
Summary(ru):    Очень быстрый бандлер и минификатор JavaScript/CSS
License:        MIT
URL:            https://esbuild.github.io
Source0:        https://github.com/evanw/esbuild/archive/refs/tags/v0.27.2.tar.gz#%{name}-%{version}.tar.gz
Source1:        %{name}-%{version}-vendor.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

ExclusiveArch:  x86_64 aarch64 loongarch64 ppc64le s390x riscv64

BuildRequires:  golang >= 1.23.12
BuildRequires:  make
# BuildRequires:  node

%description
esbuild is an extremely fast JavaScript and CSS bundler and minifier.

%description -l ru
esbuild — очень быстрый бандлер и минификатор JavaScript и CSS.

%prep
%autosetup -p1
tar -xf %{SOURCE1}

%build
export GO111MODULE=on
export GOFLAGS="-mod=vendor -buildvcs=false"

# RU: Делаем GOPATH прямо внутри дерева сборки.
# EN: Keep GOPATH inside the build tree.
export GOPATH="$PWD/.gopath"

# RU: Создаём дерево GOPATH и “подвешиваем” туда текущие исходники.
# EN: Create GOPATH tree and symlink current sources into it.
mkdir -p "$GOPATH/src/$(dirname "%{import_path}")"
ln -sfn "$PWD" "$GOPATH/src/%{import_path}"

cd "$GOPATH/src/%{import_path}"
%make_build esbuild

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}

%files
%doc README.md
%{_bindir}/%{name}

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.27.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
