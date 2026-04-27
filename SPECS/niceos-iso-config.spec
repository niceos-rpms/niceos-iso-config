%global debug_package %{nil}

Name:           niceos-iso-config
Version:        5.2
Release:        1%{?dist}
Summary:        Configuration files for building NiceOS ISO image
Summary(ru):    Конфигурационные файлы для сборки ISO-образа NiceOS

License:        Apache-2.0 AND GPL-2.0-only
URL:            https://niceos.ru
Source0:        niceos-iso-config-5.2.tar.gz
Source1:        splash.png

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
niceos-iso-config provides configuration files used to build the NiceOS ISO
image. It includes scripts and settings required for correct ISO creation and
boot configuration.

%description -l ru
niceos-iso-config содержит конфигурационные файлы для создания ISO-образа
операционной системы NiceOS. Включает скрипты и настройки, необходимые для
корректной сборки и загрузки ISO-образа.

%prep
%autosetup -p1

%build

%install
install -d -m 0755 %{buildroot}%{_datadir}/%{name}

# RU: Устанавливаем все файлы из исходников в каталог пакета (как в исходном spec).
# EN: Install all files from sources into the package directory (as in the original spec).
install -p -m 0755 * %{buildroot}%{_datadir}/%{name}
install -p -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/%{name}/splash.png

%files
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 5.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
