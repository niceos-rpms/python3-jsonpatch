Name:           python3-jsonpatch
Version:        1.33
Release:        1%{?dist}
Summary:        Applying JSON Patches in Python
Summary(ru):    Применение JSON Patch в Python

License:        BSD-3-Clause
URL:            https://pypi.python.org/pypi/jsonpatch
Source0:        https://files.pythonhosted.org/packages/42/78/18813351fe5d63acad16aec57f94ec2b70a09e53ca98145589e185423873/jsonpatch-1.33.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-jsonpointer
BuildRequires:  python3-setuptools

Requires:       python3
Requires:       python3-jsonpointer

%description
Library to apply JSON Patches according to RFC 6902.

%description -l ru
Библиотека для применения JSON Patch согласно RFC 6902.

%prep
%autosetup -n jsonpatch-%{version}

%build
%py3_build

%install
%py3_install

%if 0%{?with_check}
%check
python3 ext_tests.py && python3 tests.py
%endif

%files
%{_bindir}/jsondiff
%{_bindir}/jsonpatch
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.33-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
