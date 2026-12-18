.. _ref_release_notes:

Release notes
#############

This document contains the release notes for the PySTK project.

.. vale off

.. towncrier release notes start

`0.4.0 <https://github.com/ansys/pystk/releases/tag/v0.4.0>`_ - December 18, 2026
=================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Switch to STK 13.2.0
          - `#1180 <https://github.com/ansys/pystk/pull/1180>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump the doc group with 2 updates
          - `#1181 <https://github.com/ansys/pystk/pull/1181>`_

        * - Bump https://github.com/charliermarsh/ruff-pre-commit from v0.17.6 to 0.17.7 in the pre-commit-hooks group
          - `#1182 <https://github.com/ansys/pystk/pull/1182>`_

        * - Bump the actions group with 11 updates
          - `#1183 <https://github.com/ansys/pystk/pull/1183>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update CHANGELOG for v0.3.1
          - `#1179 <https://github.com/ansys/pystk/pull/1179>`_


`0.3.1 <https://github.com/ansys/pystk/releases/tag/v0.3.1>`_ - December 15, 2026
=================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Use app.outdir instead of app.srcdir in conf.py
          - `#1084 <https://github.com/ansys/pystk/pull/1084>`_

        * - All extra to reference optional groups
          - `#1108 <https://github.com/ansys/pystk/pull/1108>`_

        * - Integrate uv lock and tox-uv for development
          - `#1109 <https://github.com/ansys/pystk/pull/1109>`_

        * - Enforce docstring coverage with interrogate
          - `#1113 <https://github.com/ansys/pystk/pull/1113>`_

        * - Support Python versions from 3.11 up to 3.14
          - `#1140 <https://github.com/ansys/pystk/pull/1140>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Download example files
          - `#1033 <https://github.com/ansys/pystk/pull/1033>`_

        * - Vale configuration for examples
          - `#1034 <https://github.com/ansys/pystk/pull/1034>`_

        * - Jupyter widgets threading
          - `#1077 <https://github.com/ansys/pystk/pull/1077>`_

        * - Delete old mapping file
          - `#1153 <https://github.com/ansys/pystk/pull/1153>`_

        * - Synchronize with upstream internal repo
          - `#1162 <https://github.com/ansys/pystk/pull/1162>`_

        * - Update API doc and code snippets
          - `#1166 <https://github.com/ansys/pystk/pull/1166>`_

        * - Ignore latest examples until published
          - `#1172 <https://github.com/ansys/pystk/pull/1172>`_

        * - Expand \`atten\` abbreviation, remove \`DE\` expansion
          - `#1176 <https://github.com/ansys/pystk/pull/1176>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Geosynchronous phasing example
          - `#950 <https://github.com/ansys/pystk/pull/950>`_

        * - Ignore linkcheck on repository changelog links
          - `#1003 <https://github.com/ansys/pystk/pull/1003>`_

        * - Ignore linkcheck on wheelhouses
          - `#1004 <https://github.com/ansys/pystk/pull/1004>`_

        * - Add the RF Spectrum Filters Example
          - `#1042 <https://github.com/ansys/pystk/pull/1042>`_

        * - Fix search page
          - `#1046 <https://github.com/ansys/pystk/pull/1046>`_

        * - Add missile-test-interference
          - `#1051 <https://github.com/ansys/pystk/pull/1051>`_

        * - Replace affection by affecting
          - `#1057 <https://github.com/ansys/pystk/pull/1057>`_

        * - Document the use of no_graphics
          - `#1067 <https://github.com/ansys/pystk/pull/1067>`_

        * - Add solar eclipse example
          - `#1082 <https://github.com/ansys/pystk/pull/1082>`_

        * - Re-enable linkcheck for links to examples
          - `#1098 <https://github.com/ansys/pystk/pull/1098>`_

        * - Add inclination maneuver example
          - `#1121 <https://github.com/ansys/pystk/pull/1121>`_

        * - Add sun-synchronous orbit example
          - `#1123 <https://github.com/ansys/pystk/pull/1123>`_

        * - Add low-thrust spiral transfer example
          - `#1127 <https://github.com/ansys/pystk/pull/1127>`_

        * - Update CONTRIBUTORS.md with the latest contributors
          - `#1154 <https://github.com/ansys/pystk/pull/1154>`_

        * - Sort API docs and fix a few read-only property docs
          - `#1168 <https://github.com/ansys/pystk/pull/1168>`_

        * - Fixed a few names and abbreviations
          - `#1170 <https://github.com/ansys/pystk/pull/1170>`_

        * - Normalize blank lines
          - `#1174 <https://github.com/ansys/pystk/pull/1174>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump dev version to v0.4.dev0
          - `#994 <https://github.com/ansys/pystk/pull/994>`_

        * - Bump actions/upload-artifact from 7.0.0 to 7.0.1 in the actions group
          - `#995 <https://github.com/ansys/pystk/pull/995>`_

        * - Bump plotly from 6.6.0 to 6.7.0
          - `#996 <https://github.com/ansys/pystk/pull/996>`_

        * - Bump build from 1.4.2 to 1.4.3
          - `#997 <https://github.com/ansys/pystk/pull/997>`_

        * - Bump typer from 0.24.1 to 0.24.2
          - `#999 <https://github.com/ansys/pystk/pull/999>`_

        * - Bump ansys/actions from 10.2.12 to 10.3.0 in the actions group
          - `#1000 <https://github.com/ansys/pystk/pull/1000>`_

        * - Bump build from 1.4.3 to 1.4.4
          - `#1001 <https://github.com/ansys/pystk/pull/1001>`_

        * - Bump matplotlib from 3.10.8 to 3.10.9
          - `#1002 <https://github.com/ansys/pystk/pull/1002>`_

        * - Bump typer from 0.24.2 to 0.25.0
          - `#1005 <https://github.com/ansys/pystk/pull/1005>`_

        * - Bump jupyterlab from 4.5.6 to 4.5.7 in the doc group
          - `#1006 <https://github.com/ansys/pystk/pull/1006>`_

        * - Bump build from 1.4.4 to 1.5.0
          - `#1007 <https://github.com/ansys/pystk/pull/1007>`_

        * - Bump typer from 0.25.0 to 0.25.1
          - `#1008 <https://github.com/ansys/pystk/pull/1008>`_

        * - Bump pytz from 2026.1.post1 to 2026.2 in the tests group
          - `#1009 <https://github.com/ansys/pystk/pull/1009>`_

        * - Bump actions/labeler from 6.0.1 to 6.1.0 in the actions group across 1 directory
          - `#1010 <https://github.com/ansys/pystk/pull/1010>`_

        * - Bump jupyter-server from 2.17.0 to 2.18.0 in the doc group
          - `#1011 <https://github.com/ansys/pystk/pull/1011>`_

        * - Bump the doc group with 2 updates
          - `#1012 <https://github.com/ansys/pystk/pull/1012>`_, `#1040 <https://github.com/ansys/pystk/pull/1040>`_, `#1105 <https://github.com/ansys/pystk/pull/1105>`_

        * - Bump jupyter-server from 2.18.1 to 2.18.2 in the doc group
          - `#1013 <https://github.com/ansys/pystk/pull/1013>`_

        * - Bump ansys/actions from 10.3.0 to 10.3.1 in the actions group
          - `#1014 <https://github.com/ansys/pystk/pull/1014>`_

        * - Bump the doc group across 1 directory with 2 updates
          - `#1016 <https://github.com/ansys/pystk/pull/1016>`_

        * - Bump ansys-sphinx-theme from 1.8.0 to 1.8.1 in the doc group
          - `#1017 <https://github.com/ansys/pystk/pull/1017>`_

        * - Bump jupytext from 1.19.2 to 1.19.3 in the doc group
          - `#1018 <https://github.com/ansys/pystk/pull/1018>`_

        * - Bump the actions group with 2 updates
          - `#1019 <https://github.com/ansys/pystk/pull/1019>`_, `#1063 <https://github.com/ansys/pystk/pull/1063>`_, `#1117 <https://github.com/ansys/pystk/pull/1117>`_

        * - Bump ansys-sphinx-theme from 1.8.1 to 1.8.2 in the doc group
          - `#1020 <https://github.com/ansys/pystk/pull/1020>`_

        * - Bump safety from 3.7.0 to 3.8.0
          - `#1021 <https://github.com/ansys/pystk/pull/1021>`_

        * - Bump typer from 0.25.1 to 0.26.1
          - `#1022 <https://github.com/ansys/pystk/pull/1022>`_

        * - Bump typer from 0.26.1 to 0.26.2
          - `#1023 <https://github.com/ansys/pystk/pull/1023>`_

        * - Bump jupyter-server from 2.18.2 to 2.19.0 in the doc group
          - `#1024 <https://github.com/ansys/pystk/pull/1024>`_

        * - Bump safety from 3.8.0 to 3.8.1
          - `#1025 <https://github.com/ansys/pystk/pull/1025>`_

        * - Bump typer from 0.26.2 to 0.26.4
          - `#1026 <https://github.com/ansys/pystk/pull/1026>`_

        * - Bump typer from 0.26.4 to 0.26.5
          - `#1027 <https://github.com/ansys/pystk/pull/1027>`_

        * - Bump actions/checkout from 6.0.2 to 6.0.3 in the actions group
          - `#1028 <https://github.com/ansys/pystk/pull/1028>`_

        * - Bump typer from 0.26.5 to 0.26.7
          - `#1029 <https://github.com/ansys/pystk/pull/1029>`_

        * - Bump jupyterlab from 4.5.7 to 4.5.8 in the doc group across 1 directory
          - `#1031 <https://github.com/ansys/pystk/pull/1031>`_

        * - Bump plotly from 6.7.0 to 6.8.0
          - `#1032 <https://github.com/ansys/pystk/pull/1032>`_

        * - Bump codecov/codecov-action from 6.0.1 to 7.0.0 in the actions group
          - `#1035 <https://github.com/ansys/pystk/pull/1035>`_

        * - Bump ipykernel from 6.31.0 to 7.3.0
          - `#1036 <https://github.com/ansys/pystk/pull/1036>`_

        * - Bump ansys-sphinx-theme from 1.8.2 to 1.9.0 in the doc group
          - `#1037 <https://github.com/ansys/pystk/pull/1037>`_

        * - Bump pytest from 9.0.3 to 9.1.0 in the tests group
          - `#1039 <https://github.com/ansys/pystk/pull/1039>`_

        * - Bump actions/checkout from 6.0.3 to 7.0.0 in the actions group
          - `#1041 <https://github.com/ansys/pystk/pull/1041>`_

        * - Bump jupyterlab from 4.5.9 to 4.6.0 in the doc group
          - `#1043 <https://github.com/ansys/pystk/pull/1043>`_

        * - Bump pytest from 9.1.0 to 9.1.1 in the tests group across 1 directory
          - `#1044 <https://github.com/ansys/pystk/pull/1044>`_

        * - Bump jupytext from 1.19.3 to 1.19.4 in the doc group
          - `#1045 <https://github.com/ansys/pystk/pull/1045>`_

        * - Bump actions/setup-python from 6.2.0 to 6.3.0 in the actions group
          - `#1047 <https://github.com/ansys/pystk/pull/1047>`_

        * - Bump typer from 0.26.7 to 0.26.8
          - `#1048 <https://github.com/ansys/pystk/pull/1048>`_

        * - Bump the actions group with 11 updates
          - `#1049 <https://github.com/ansys/pystk/pull/1049>`_, `#1080 <https://github.com/ansys/pystk/pull/1080>`_, `#1081 <https://github.com/ansys/pystk/pull/1081>`_, `#1083 <https://github.com/ansys/pystk/pull/1083>`_, `#1085 <https://github.com/ansys/pystk/pull/1085>`_, `#1091 <https://github.com/ansys/pystk/pull/1091>`_, `#1132 <https://github.com/ansys/pystk/pull/1132>`_, `#1137 <https://github.com/ansys/pystk/pull/1137>`_, `#1155 <https://github.com/ansys/pystk/pull/1155>`_, `#1160 <https://github.com/ansys/pystk/pull/1160>`_

        * - Bump jupyterlab from 4.6.0 to 4.6.1 in the doc group across 1 directory
          - `#1050 <https://github.com/ansys/pystk/pull/1050>`_

        * - Bump actions/labeler from 6.1.0 to 6.2.0 in the actions group
          - `#1052 <https://github.com/ansys/pystk/pull/1052>`_

        * - Bump sphinxcontrib-mermaid from 2.0.2 to 2.0.3 in the doc group across 1 directory
          - `#1053 <https://github.com/ansys/pystk/pull/1053>`_

        * - Bump plotly from 6.8.0 to 6.9.0
          - `#1054 <https://github.com/ansys/pystk/pull/1054>`_

        * - Bump typer from 0.26.8 to 0.27.0
          - `#1058 <https://github.com/ansys/pystk/pull/1058>`_

        * - Bump the actions group across 1 directory with 13 updates
          - `#1060 <https://github.com/ansys/pystk/pull/1060>`_

        * - Bump sphinxcontrib-mermaid from 2.0.3 to 2.1.0 in the doc group
          - `#1062 <https://github.com/ansys/pystk/pull/1062>`_

        * - Bump jupyterlab from 4.6.1 to 4.6.2 in the doc group
          - `#1064 <https://github.com/ansys/pystk/pull/1064>`_

        * - Bump jupytext from 1.19.4 to 1.19.5 in the doc group
          - `#1065 <https://github.com/ansys/pystk/pull/1065>`_

        * - Bump pytz from 2026.2 to 2026.3.post1 in the tests group
          - `#1068 <https://github.com/ansys/pystk/pull/1068>`_

        * - Bump ansys/actions to v10.3.6
          - `#1070 <https://github.com/ansys/pystk/pull/1070>`_

        * - Bump pypa/gh-action-pypi-publish from 1.14.1 to 1.14.2 in the actions group
          - `#1071 <https://github.com/ansys/pystk/pull/1071>`_

        * - Bump libcst from 1.8.6 to 1.9.0
          - `#1074 <https://github.com/ansys/pystk/pull/1074>`_

        * - Bump typer from 0.27.0 to 0.27.1
          - `#1075 <https://github.com/ansys/pystk/pull/1075>`_

        * - Update flit-core requirement from <4,>=3.2 to >=3.2,<5
          - `#1076 <https://github.com/ansys/pystk/pull/1076>`_

        * - Bump jupyterlab from 4.6.2 to 4.6.3 in the doc group
          - `#1079 <https://github.com/ansys/pystk/pull/1079>`_

        * - Bump vale from 3.13.0.0 to 3.17.1.0
          - `#1087 <https://github.com/ansys/pystk/pull/1087>`_

        * - Bump vale from 3.17.1.0 to 3.18.0.0
          - `#1088 <https://github.com/ansys/pystk/pull/1088>`_

        * - Bump plotly from 6.9.0 to 7.0.0
          - `#1089 <https://github.com/ansys/pystk/pull/1089>`_

        * - Bump jupyter-server from 2.20.0 to 2.21.0 in the doc group
          - `#1090 <https://github.com/ansys/pystk/pull/1090>`_

        * - Bump build from 1.5.0 to 1.6.0
          - `#1092 <https://github.com/ansys/pystk/pull/1092>`_

        * - Bump typer from 0.27.1 to 0.27.2
          - `#1093 <https://github.com/ansys/pystk/pull/1093>`_

        * - Bump vale from 3.18.0.0 to 3.19.0.0
          - `#1095 <https://github.com/ansys/pystk/pull/1095>`_

        * - Bump sphinxcontrib-mermaid from 2.1.0 to 2.1.1 in the doc group
          - `#1096 <https://github.com/ansys/pystk/pull/1096>`_

        * - Bump vale from 3.19.0.0 to 3.20.0.0
          - `#1101 <https://github.com/ansys/pystk/pull/1101>`_

        * - Bump build from 1.6.0 to 1.6.1
          - `#1102 <https://github.com/ansys/pystk/pull/1102>`_

        * - Bump vale from 3.20.0.0 to 3.21.0.0
          - `#1103 <https://github.com/ansys/pystk/pull/1103>`_

        * - Bump codecov/codecov-action from 7.0.0 to 7.1.0 in the actions group
          - `#1104 <https://github.com/ansys/pystk/pull/1104>`_

        * - Bump plotly from 7.0.0 to 7.1.0
          - `#1106 <https://github.com/ansys/pystk/pull/1106>`_

        * - Bump codecov/codecov-action from 7.1.0 to 7.1.1 in the actions group
          - `#1107 <https://github.com/ansys/pystk/pull/1107>`_

        * - Bump vale from 3.21.0.0 to 3.22.0.0
          - `#1110 <https://github.com/ansys/pystk/pull/1110>`_

        * - Bump jupyterlab from 4.6.3 to 4.6.4 in the doc group
          - `#1111 <https://github.com/ansys/pystk/pull/1111>`_

        * - Bump pytz from 2026.3.post1 to 2026.4 in the tests group
          - `#1112 <https://github.com/ansys/pystk/pull/1112>`_

        * - Bump pytz from 2026.4 to 2026.5 in the tests group
          - `#1114 <https://github.com/ansys/pystk/pull/1114>`_

        * - Bump jupytext from 1.19.5 to 1.19.6 in the doc group
          - `#1115 <https://github.com/ansys/pystk/pull/1115>`_

        * - Bump typer from 0.27.2 to 0.27.3
          - `#1116 <https://github.com/ansys/pystk/pull/1116>`_

        * - Bump nbconvert from 7.17.1 to 7.17.2 in the doc group
          - `#1118 <https://github.com/ansys/pystk/pull/1118>`_

        * - Add dev dependency group using include-group
          - `#1120 <https://github.com/ansys/pystk/pull/1120>`_

        * - Bump vale from 3.22.0.0 to 3.25.1.0
          - `#1130 <https://github.com/ansys/pystk/pull/1130>`_

        * - Bump the tests group across 1 directory with 2 updates
          - `#1134 <https://github.com/ansys/pystk/pull/1134>`_

        * - Bump jupyterlab from 4.6.4 to 4.6.5 in the doc group across 1 directory
          - `#1135 <https://github.com/ansys/pystk/pull/1135>`_

        * - Bump vale from 3.25.1.0 to 3.26.0.1
          - `#1136 <https://github.com/ansys/pystk/pull/1136>`_

        * - Bump the pre-commit-hooks group across 1 directory with 5 updates
          - `#1141 <https://github.com/ansys/pystk/pull/1141>`_

        * - Bump the doc group across 1 directory with 5 updates
          - `#1144 <https://github.com/ansys/pystk/pull/1144>`_

        * - Update typer requirement from <0.26.0,>=0.16.0 to >=0.16.0,<0.30.0
          - `#1145 <https://github.com/ansys/pystk/pull/1145>`_

        * - Bump pandas from 2.3.3 to 3.1.1
          - `#1146 <https://github.com/ansys/pystk/pull/1146>`_

        * - Bump matplotlib from 3.10.9 to 3.11.2
          - `#1147 <https://github.com/ansys/pystk/pull/1147>`_

        * - Bump ipykernel from 7.3.0 to 7.4.0
          - `#1148 <https://github.com/ansys/pystk/pull/1148>`_

        * - Bump vale from 3.26.0.1 to 3.27.0.0
          - `#1152 <https://github.com/ansys/pystk/pull/1152>`_

        * - Bump jupytext from 1.19.6 to 1.19.7 in the doc group
          - `#1156 <https://github.com/ansys/pystk/pull/1156>`_

        * - Bump vale from 3.27.0.0 to 3.28.1.0
          - `#1157 <https://github.com/ansys/pystk/pull/1157>`_

        * - Bump plotly from 7.1.0 to 7.2.0
          - `#1161 <https://github.com/ansys/pystk/pull/1161>`_

        * - Bump vale from 3.28.1.0 to 3.29.0.0
          - `#1163 <https://github.com/ansys/pystk/pull/1163>`_

        * - Bump pandas from 3.1.1 to 3.1.2
          - `#1164 <https://github.com/ansys/pystk/pull/1164>`_

        * - Bump https://github.com/ansys/pre-commit-hooks from v0.8.1 to 0.8.4 in the pre-commit-hooks group
          - `#1165 <https://github.com/ansys/pystk/pull/1165>`_

        * - Bump https://github.com/tox-dev/pyproject-fmt from v2.31.3 to 2.31.4 in the pre-commit-hooks group
          - `#1167 <https://github.com/ansys/pystk/pull/1167>`_

        * - Bump jupyterlab from 4.6.6 to 4.6.7 in the doc group
          - `#1169 <https://github.com/ansys/pystk/pull/1169>`_

        * - Bump jupytext from 1.19.7 to 1.19.8 in the doc group
          - `#1177 <https://github.com/ansys/pystk/pull/1177>`_

        * - Bump the pre-commit-hooks group with 2 updates
          - `#1178 <https://github.com/ansys/pystk/pull/1178>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update CHANGELOG for v0.3.0
          - `#993 <https://github.com/ansys/pystk/pull/993>`_

        * - Update pre-commit and ansys/actions
          - `#1119 <https://github.com/ansys/pystk/pull/1119>`_

        * - Update license headers
          - `#1122 <https://github.com/ansys/pystk/pull/1122>`_

        * - Do not build examples when running linkcheck
          - `#1124 <https://github.com/ansys/pystk/pull/1124>`_

        * - Add pre-commit ecosystem to dependabot
          - `#1125 <https://github.com/ansys/pystk/pull/1125>`_

        * - Update missing or outdated files
          - `#1158 <https://github.com/ansys/pystk/pull/1158>`_

        * - Freeze hook versions in the \`\`.pre-commit-config.yaml\`\` file
          - `#1159 <https://github.com/ansys/pystk/pull/1159>`_

        * - Explicitly install unzip on Windows runners
          - `#1171 <https://github.com/ansys/pystk/pull/1171>`_, `#1175 <https://github.com/ansys/pystk/pull/1175>`_


  .. tab-item:: Test

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Pin matplotlib at 3.10.9
          - `#1038 <https://github.com/ansys/pystk/pull/1038>`_

        * - Improve flaky test
          - `#1151 <https://github.com/ansys/pystk/pull/1151>`_


`0.3.0 <https://github.com/ansys/pystk/releases/tag/v0.3.0>`_ - April 17, 2026
==============================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Switch the repo to STK 13.1.0
          - `#988 <https://github.com/ansys/pystk/pull/988>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Build: bump sphinxcontrib-mermaid from 1.1.0 to 1.2.2 in the doc group
          - `#901 <https://github.com/ansys/pystk/pull/901>`_

        * - Bump ansys/actions from 10.2.0 to 10.2.2 in the actions group
          - `#905 <https://github.com/ansys/pystk/pull/905>`_

        * - Bump sphinxcontrib-mermaid from 1.2.2 to 1.2.3 in the doc group
          - `#910 <https://github.com/ansys/pystk/pull/910>`_

        * - Bump the doc group with 2 updates
          - `#914 <https://github.com/ansys/pystk/pull/914>`_, `#966 <https://github.com/ansys/pystk/pull/966>`_

        * - Bump the actions group with 2 updates
          - `#915 <https://github.com/ansys/pystk/pull/915>`_, `#921 <https://github.com/ansys/pystk/pull/921>`_

        * - Bump pytest from 9.0.1 to 9.0.2 in the tests group
          - `#917 <https://github.com/ansys/pystk/pull/917>`_

        * - Bump codecov/codecov-action from 5.5.1 to 5.5.2 in the actions group
          - `#918 <https://github.com/ansys/pystk/pull/918>`_

        * - Bump matplotlib from 3.10.7 to 3.10.8
          - `#919 <https://github.com/ansys/pystk/pull/919>`_

        * - Bump jupyterlab from 4.5.0 to 4.5.1 in the doc group
          - `#920 <https://github.com/ansys/pystk/pull/920>`_

        * - Bump typer from 0.20.0 to 0.20.1
          - `#922 <https://github.com/ansys/pystk/pull/922>`_

        * - Bump typer from 0.20.1 to 0.21.0
          - `#923 <https://github.com/ansys/pystk/pull/923>`_

        * - Bump typer from 0.21.0 to 0.21.1
          - `#929 <https://github.com/ansys/pystk/pull/929>`_

        * - Bump build from 1.3.0 to 1.4.0
          - `#931 <https://github.com/ansys/pystk/pull/931>`_

        * - Bump plotly from 6.5.0 to 6.5.1
          - `#932 <https://github.com/ansys/pystk/pull/932>`_

        * - Bump the doc group across 1 directory with 2 updates
          - `#934 <https://github.com/ansys/pystk/pull/934>`_, `#964 <https://github.com/ansys/pystk/pull/964>`_, `#977 <https://github.com/ansys/pystk/pull/977>`_

        * - Bump plotly from 6.5.1 to 6.5.2
          - `#936 <https://github.com/ansys/pystk/pull/936>`_

        * - Bump actions/checkout from 6.0.1 to 6.0.2 in the actions group
          - `#937 <https://github.com/ansys/pystk/pull/937>`_

        * - Bump bandit[toml] from 1.9.2 to 1.9.3
          - `#939 <https://github.com/ansys/pystk/pull/939>`_

        * - Bump ansys/actions from 10.2.3 to 10.2.4 in the actions group
          - `#940 <https://github.com/ansys/pystk/pull/940>`_

        * - Bump actions/setup-python from 6.1.0 to 6.2.0 in the actions group
          - `#942 <https://github.com/ansys/pystk/pull/942>`_

        * - Bump the doc group across 1 directory with 3 updates
          - `#943 <https://github.com/ansys/pystk/pull/943>`_

        * - Bump nbconvert from 7.16.6 to 7.17.0 in the doc group
          - `#949 <https://github.com/ansys/pystk/pull/949>`_

        * - Bump ansys/actions from 10.2.4 to 10.2.5 in the actions group
          - `#953 <https://github.com/ansys/pystk/pull/953>`_

        * - Bump typer from 0.21.1 to 0.23.0
          - `#956 <https://github.com/ansys/pystk/pull/956>`_

        * - Bump typer from 0.23.0 to 0.24.0
          - `#962 <https://github.com/ansys/pystk/pull/962>`_

        * - Bump ansys/actions from 10.2.5 to 10.2.6 in the actions group
          - `#963 <https://github.com/ansys/pystk/pull/963>`_

        * - Bump ansys/actions from 10.2.6 to 10.2.7 in the actions group
          - `#965 <https://github.com/ansys/pystk/pull/965>`_

        * - Bump typer from 0.24.0 to 0.24.1
          - `#967 <https://github.com/ansys/pystk/pull/967>`_

        * - Bump bandit[toml] from 1.9.3 to 1.9.4
          - `#969 <https://github.com/ansys/pystk/pull/969>`_

        * - Bump pytz from 2025.2 to 2026.1.post1 in the tests group
          - `#971 <https://github.com/ansys/pystk/pull/971>`_

        * - Bump plotly from 6.5.2 to 6.6.0
          - `#972 <https://github.com/ansys/pystk/pull/972>`_

        * - Bump the actions group across 1 directory with 2 updates
          - `#973 <https://github.com/ansys/pystk/pull/973>`_, `#976 <https://github.com/ansys/pystk/pull/976>`_

        * - Bump ansys/actions from 10.2.9 to 10.2.10 in the actions group across 1 directory
          - `#980 <https://github.com/ansys/pystk/pull/980>`_

        * - Bump pytest-cov from 7.0.0 to 7.1.0 in the tests group
          - `#981 <https://github.com/ansys/pystk/pull/981>`_

        * - Bump ansys/actions from 10.2.10 to 10.2.12 in the actions group
          - `#982 <https://github.com/ansys/pystk/pull/982>`_

        * - Bump pytest-mpl from 0.18.0 to 0.19.0 in the tests group
          - `#984 <https://github.com/ansys/pystk/pull/984>`_

        * - Bump build from 1.4.0 to 1.4.2
          - `#985 <https://github.com/ansys/pystk/pull/985>`_

        * - Bump codecov/codecov-action from 5.5.2 to 6.0.0 in the actions group
          - `#986 <https://github.com/ansys/pystk/pull/986>`_

        * - Bump pytest from 9.0.2 to 9.0.3 in the tests group
          - `#990 <https://github.com/ansys/pystk/pull/990>`_

        * - Bump pypa/gh-action-pypi-publish from 1.13.0 to 1.14.0 in the actions group
          - `#991 <https://github.com/ansys/pystk/pull/991>`_

        * - Bump nbconvert from 7.17.0 to 7.17.1 in the doc group
          - `#992 <https://github.com/ansys/pystk/pull/992>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Docs: update broken link
          - `#908 <https://github.com/ansys/pystk/pull/908>`_

        * - Replaced broken link to RST documentation
          - `#944 <https://github.com/ansys/pystk/pull/944>`_

        * - Improve docker install documentation
          - `#958 <https://github.com/ansys/pystk/pull/958>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Stop using docker network host
          - `#913 <https://github.com/ansys/pystk/pull/913>`_

        * - Link to docker compose release notes
          - `#927 <https://github.com/ansys/pystk/pull/927>`_

        * - Missing permissions
          - `#945 <https://github.com/ansys/pystk/pull/945>`_

        * - Installation path for STK 13.0 in windows containers
          - `#947 <https://github.com/ansys/pystk/pull/947>`_

        * - Pin tox to 4.38.0
          - `#960 <https://github.com/ansys/pystk/pull/960>`_

        * - Skip jupyter-rfb license compatibility check
          - `#979 <https://github.com/ansys/pystk/pull/979>`_

        * - Fix globe/map doc snapshots with latest jupyter_rfb
          - `#983 <https://github.com/ansys/pystk/pull/983>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update CHANGELOG for v0.2.0
          - `#862 <https://github.com/ansys/pystk/pull/862>`_

        * - Chore: update CHANGELOG for v0.2.1
          - `#904 <https://github.com/ansys/pystk/pull/904>`_

        * - Update CHANGELOG for v0.1.3
          - `#909 <https://github.com/ansys/pystk/pull/909>`_

        * - Update copyright headers to reference 2026.
          - `#924 <https://github.com/ansys/pystk/pull/924>`_

        * - Re-enable vale for PR workflow
          - `#989 <https://github.com/ansys/pystk/pull/989>`_


`0.2.1 <https://github.com/ansys/pystk/releases/tag/v0.2.1>`_ - December 03, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Hooks for YAML and pyproject.toml files
          - `#865 <https://github.com/ansys/pystk/pull/865>`_

        * - Switch the repo to STK 13.0.1
          - `#900 <https://github.com/ansys/pystk/pull/900>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump pandas from 2.3.2 to 2.3.3
          - `#857 <https://github.com/ansys/pystk/pull/857>`_

        * - Bump ansys-sphinx-theme from 1.6.1 to 1.6.3 in the doc group
          - `#859 <https://github.com/ansys/pystk/pull/859>`_

        * - Bump plotly from 6.3.0 to 6.3.1
          - `#863 <https://github.com/ansys/pystk/pull/863>`_

        * - Bump matplotlib from 3.10.6 to 3.10.7
          - `#868 <https://github.com/ansys/pystk/pull/868>`_

        * - Update pre-commit hooks and use hashed versions
          - `#871 <https://github.com/ansys/pystk/pull/871>`_

        * - Bump jupytext from 1.17.3 to 1.18.1 in the doc group
          - `#875 <https://github.com/ansys/pystk/pull/875>`_

        * - Bump typer from 0.19.2 to 0.20.0
          - `#876 <https://github.com/ansys/pystk/pull/876>`_

        * - Bump jupyterlab from 4.4.9 to 4.4.10 in the doc group
          - `#878 <https://github.com/ansys/pystk/pull/878>`_

        * - Bump the actions group across 1 directory with 3 updates
          - `#884 <https://github.com/ansys/pystk/pull/884>`_

        * - Bump vale from 3.12.0.2 to 3.13.0.0
          - `#885 <https://github.com/ansys/pystk/pull/885>`_

        * - Bump libcst from 1.8.5 to 1.8.6
          - `#888 <https://github.com/ansys/pystk/pull/888>`_

        * - Bump plotly from 6.3.1 to 6.4.0
          - `#889 <https://github.com/ansys/pystk/pull/889>`_

        * - Bump safety from 3.6.2 to 3.7.0
          - `#890 <https://github.com/ansys/pystk/pull/890>`_

        * - Bump the tests group across 1 directory with 2 updates
          - `#892 <https://github.com/ansys/pystk/pull/892>`_

        * - Bump plotly from 6.4.0 to 6.5.0
          - `#894 <https://github.com/ansys/pystk/pull/894>`_

        * - Bump the doc group across 1 directory with 4 updates
          - `#897 <https://github.com/ansys/pystk/pull/897>`_

        * - Bump bandit[toml] from 1.8.6 to 1.9.2
          - `#898 <https://github.com/ansys/pystk/pull/898>`_

        * - Bump the actions group across 1 directory with 2 updates
          - `#899 <https://github.com/ansys/pystk/pull/899>`_

        * - Build: bump ansys/actions from 10.1.5 to 10.2.0 in the actions group
          - `#902 <https://github.com/ansys/pystk/pull/902>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Remove PyPI installation tab for development versions
          - `#870 <https://github.com/ansys/pystk/pull/870>`_

        * - Add instructions on how to create account
          - `#880 <https://github.com/ansys/pystk/pull/880>`_

        * - Disable the Show Source link in the sidebar
          - `#886 <https://github.com/ansys/pystk/pull/886>`_

        * - Only use wheelhouses for all dependencies
          - `#887 <https://github.com/ansys/pystk/pull/887>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Close widget before STK shutdown
          - `#864 <https://github.com/ansys/pystk/pull/864>`_

        * - Fix doc build
          - `#874 <https://github.com/ansys/pystk/pull/874>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Label strategy for changelog fragments
          - `#872 <https://github.com/ansys/pystk/pull/872>`_

        * - Ci(release): use stable images
          - `#903 <https://github.com/ansys/pystk/pull/903>`_


  .. tab-item:: Test

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update tests to use local data
          - `#882 <https://github.com/ansys/pystk/pull/882>`_


`0.2.0 <https://github.com/ansys/pystk/releases/tag/v0.2.0>`_ - October 09, 2025
================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Switch the repo to STK 13.0.0
          - `#837 <https://github.com/ansys/pystk/pull/837>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump jupytext from 1.17.2 to 1.17.3 in the doc group
          - `#819 <https://github.com/ansys/pystk/pull/819>`_

        * - Bump matplotlib from 3.10.5 to 3.10.6
          - `#822 <https://github.com/ansys/pystk/pull/822>`_

        * - Bump typer from 0.16.1 to 0.17.3
          - `#823 <https://github.com/ansys/pystk/pull/823>`_

        * - Bump jupyterlab from 4.4.6 to 4.4.7 in the doc group
          - `#825 <https://github.com/ansys/pystk/pull/825>`_

        * - Bump pytest from 8.4.1 to 8.4.2 in the tests group
          - `#826 <https://github.com/ansys/pystk/pull/826>`_

        * - Bump ansys-sphinx-theme from 1.6.0 to 1.6.1 in the doc group
          - `#827 <https://github.com/ansys/pystk/pull/827>`_

        * - Bump the actions group across 1 directory with 4 updates
          - `#829 <https://github.com/ansys/pystk/pull/829>`_

        * - Bump pytest-cov from 6.2.1 to 6.3.0 in the tests group
          - `#831 <https://github.com/ansys/pystk/pull/831>`_

        * - Bump typer from 0.17.3 to 0.17.4
          - `#832 <https://github.com/ansys/pystk/pull/832>`_

        * - Bump vale from 3.12.0.1 to 3.12.0.2
          - `#833 <https://github.com/ansys/pystk/pull/833>`_

        * - Bump pytest-cov from 6.3.0 to 7.0.0 in the tests group
          - `#834 <https://github.com/ansys/pystk/pull/834>`_

        * - Bump libcst from 1.8.2 to 1.8.4
          - `#835 <https://github.com/ansys/pystk/pull/835>`_

        * - Bump ansys/actions from 10.0.20 to 10.1.1 in the actions group
          - `#836 <https://github.com/ansys/pystk/pull/836>`_

        * - Bump ansys/actions from 10.1.1 to 10.1.2 in the actions group
          - `#838 <https://github.com/ansys/pystk/pull/838>`_

        * - Bump ansys/actions from 10.1.2 to 10.1.3 in the actions group
          - `#842 <https://github.com/ansys/pystk/pull/842>`_

        * - Bump typer from 0.17.4 to 0.19.1
          - `#843 <https://github.com/ansys/pystk/pull/843>`_

        * - Bump typer from 0.19.1 to 0.19.2
          - `#845 <https://github.com/ansys/pystk/pull/845>`_

        * - Bump safety from 3.6.1 to 3.6.2
          - `#846 <https://github.com/ansys/pystk/pull/846>`_

        * - Bump ansys/actions from 10.1.3 to 10.1.4 in the actions group
          - `#847 <https://github.com/ansys/pystk/pull/847>`_

        * - Bump jupyterlab from 4.4.7 to 4.4.8 in the doc group
          - `#849 <https://github.com/ansys/pystk/pull/849>`_

        * - Bump libcst from 1.8.4 to 1.8.5
          - `#850 <https://github.com/ansys/pystk/pull/850>`_

        * - Bump jupyterlab from 4.4.8 to 4.4.9 in the doc group
          - `#853 <https://github.com/ansys/pystk/pull/853>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Fix building the STK docker images with latest docker which uses Bake
          - `#821 <https://github.com/ansys/pystk/pull/821>`_

        * - Pedantic warnings
          - `#830 <https://github.com/ansys/pystk/pull/830>`_

        * - Use Python 3.10 for testing
          - `#840 <https://github.com/ansys/pystk/pull/840>`_

        * - Empty environment variable
          - `#844 <https://github.com/ansys/pystk/pull/844>`_

        * - Use runner name when starting a new container
          - `#848 <https://github.com/ansys/pystk/pull/848>`_

        * - Adjust container name in nightly build
          - `#851 <https://github.com/ansys/pystk/pull/851>`_

        * - Use raw link to display logo
          - `#852 <https://github.com/ansys/pystk/pull/852>`_

        * - Image name in tests job
          - `#855 <https://github.com/ansys/pystk/pull/855>`_

        * - Ignore python, jupyter, and PDF artifacts
          - `#860 <https://github.com/ansys/pystk/pull/860>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update CHANGELOG for v0.1.2
          - `#816 <https://github.com/ansys/pystk/pull/816>`_

        * - Setup multi-runners strategy
          - `#841 <https://github.com/ansys/pystk/pull/841>`_


`0.1.3 <https://github.com/ansys/pystk/releases/tag/v0.1.3>`_ - December 05, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Switch the 0.1 branch to stk12.10.1
          - `#907 <https://github.com/ansys/pystk/pull/907>`_


`0.1.2 <https://github.com/ansys/pystk/releases/tag/v0.1.2>`_ - September 05, 2025
==================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - More graph wrappers
          - `#794 <https://github.com/ansys/pystk/pull/794>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump matplotlib from 3.10.3 to 3.10.5
          - `#788 <https://github.com/ansys/pystk/pull/788>`_

        * - Bump build from 1.2.2.post1 to 1.3.0
          - `#790 <https://github.com/ansys/pystk/pull/790>`_

        * - Bump actions/download-artifact from 4 to 5 in the actions group
          - `#793 <https://github.com/ansys/pystk/pull/793>`_

        * - Bump actions/checkout from 4 to 5 in the actions group
          - `#795 <https://github.com/ansys/pystk/pull/795>`_

        * - Bump plotly from 6.2.0 to 6.3.0
          - `#797 <https://github.com/ansys/pystk/pull/797>`_

        * - Bump the doc group across 1 directory with 2 updates
          - `#800 <https://github.com/ansys/pystk/pull/800>`_

        * - Bump pandas from 2.3.1 to 2.3.2
          - `#804 <https://github.com/ansys/pystk/pull/804>`_

        * - Bump jupyter-server from 2.16.0 to 2.17.0 in the doc group
          - `#805 <https://github.com/ansys/pystk/pull/805>`_

        * - Bump vale from 3.12.0.0 to 3.12.0.1
          - `#806 <https://github.com/ansys/pystk/pull/806>`_

        * - Bump ansys/actions from 10.0.15 to 10.0.16 in the actions group
          - `#810 <https://github.com/ansys/pystk/pull/810>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Alphabetize methods, properties in doc
          - `#786 <https://github.com/ansys/pystk/pull/786>`_

        * - Tweak migration guide
          - `#791 <https://github.com/ansys/pystk/pull/791>`_

        * - Add compatibility table
          - `#801 <https://github.com/ansys/pystk/pull/801>`_

        * - Fix ``datatable`` background style for dark theme
          - `#815 <https://github.com/ansys/pystk/pull/815>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update codecov badge
          - `#789 <https://github.com/ansys/pystk/pull/789>`_

        * - Include wheelhouse artifacts in releases
          - `#792 <https://github.com/ansys/pystk/pull/792>`_

        * - Restore linkcheck for changelog
          - `#796 <https://github.com/ansys/pystk/pull/796>`_

        * - Pin typer package to prevent AttributeError
          - `#807 <https://github.com/ansys/pystk/pull/807>`_

        * - Non-breaking space and invalid variable names
          - `#811 <https://github.com/ansys/pystk/pull/811>`_

        * - Invalid variable names
          - `#814 <https://github.com/ansys/pystk/pull/814>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update CHANGELOG for v0.1.1
          - `#785 <https://github.com/ansys/pystk/pull/785>`_

        * - Enable codecov
          - `#787 <https://github.com/ansys/pystk/pull/787>`_

        * - General improvements
          - `#802 <https://github.com/ansys/pystk/pull/802>`_

        * - Update classifiers to include Python 3.10
          - `#808 <https://github.com/ansys/pystk/pull/808>`_


`0.1.1 <https://github.com/ansys/pystk/releases/tag/v0.1.1>`_ - August 06, 2025
===============================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - First release of PySTK
          - `#784 <https://github.com/ansys/pystk/pull/784>`_


.. vale on
