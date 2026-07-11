%global tl_name luatex-type-definitions
%global tl_revision 75890

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2.0
Release:	%{tl_revision}.1
Summary:	Type definitions for the Lua API of LuaTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/generic/luatex-type-definitions
License:	gpl2+
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luatex-type-definitions.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luatex-type-definitions.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
LuaTeX has a very large Lua API. This project tries to make this API
accessible in the text editor of your choice. This is made possible by
the lua-language-server -- a server that implements the Language Server
Protocol (LSP) for the Lua language. Features such as code completion,
syntax highlighting, and marking of warnings and errors should therefore
not only be possible in Visual Studio Code, but in a large number of
editors that support the LSP.

