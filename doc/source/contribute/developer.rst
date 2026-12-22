Contributing as a developer
###########################

.. grid:: 1 1 3 3

    .. grid-item-card:: :fa:`code-fork` Fork the repository
        :padding: 2 2 2 2
        :link: fork-the-repository
        :link-type: ref

        Learn how to fork the project and get your own copy.

    .. grid-item-card:: :fa:`download` Clone the repository
        :padding: 2 2 2 2
        :link: clone-the-repository
        :link-type: ref

        Download your own copy on your local machine.

    .. grid-item-card:: :fa:`download` Install for developers
        :padding: 2 2 2 2
        :link: install-for-developers
        :link-type: ref

        Install the project in editable mode.

    .. grid-item-card:: :fab:`docker` Build Docker containers
        :padding: 2 2 2 2
        :link: build-docker-containers
        :link-type: ref

        Build the Docker containers for testing.

    .. grid-item-card:: :fab:`docker` Work inside the containers
        :padding: 2 2 2 2
        :link: work-inside-containers
        :link-type: ref

        Run commands, Jupyter Lab, and a desktop inside a container.

    .. grid-item-card:: :fa:`vial-circle-check` Run the tests
        :padding: 2 2 2 2
        :link: run-tests
        :link-type: ref

        Verify your changes by testing the project.

    .. grid-item-card:: :fa:`file-code` Regenerate API documentation assets
        :padding: 2 2 2 2
        :link: regenerate-api-documentation-assets
        :link-type: ref

        Rebuild the generated assets for the API documentation extension.

    .. grid-item-card:: :fa:`arrows-spin` Run the CI/CD pipelines
        :padding: 2 2 2 2
        :link: run-pipelines
        :link-type: ref

        Understand the different CI/CD pipelines.


.. _fork-the-repository:

Fork the repository
===================

Forking the repository is the first step to contributing to the project. This
allows you to have your own copy of the project so you can make changes without
affecting the main project. Once you have made your changes, you can submit a
pull-request to the main project to have your changes reviewed and merged.

.. button-link:: https://github.com/ansys/pystk/fork
    :color: primary
    :align: center

    :fa:`code-fork` Fork this project

.. note::

    If you are an Ansys employee, you can skip this step.

.. _clone-the-repository:

Clone the repository
====================

Make sure you `configure SSH`_ with your GitHub
account. This allows you to clone the repository without having to use tokens
or passwords. Also, make sure you have `git`_ installed on your machine.

To clone the repository using SSH, run:

.. code-block:: bash

    git clone git@github.com:ansys/pystk

.. note::

    If you are not an Ansys employee, you need to :ref:`fork the repository <Fork the repository>` and
    replace ``ansys`` with your GitHub user name in the ``git clone``
    command.

.. _install-for-developers:

Install for developers
======================

Installing PySTK in development mode allows you to make changes to the code
and see the changes reflected in your environment without having to reinstall
the library every time you make a change.

Virtual environment
-------------------

Start by navigating to the project's root directory by running:

.. code-block::

    cd pystk

Then, create a new virtual environment named ``.venv`` to isolate your system's
Python environment by running:

.. code-block:: text

    python -m venv .venv

Finally, activate this environment by running:

.. tab-set::

    .. tab-item:: Windows

        .. tab-set::

            .. tab-item:: CMD

                .. code-block:: text

                    .venv\Scripts\activate.bat

            .. tab-item:: PowerShell

                .. code-block:: text

                    .venv\Scripts\Activate.ps1

    .. tab-item:: macOS/Linux/UNIX

        .. code-block:: text

            source .venv/bin/activate

Development mode
----------------

Now, install PySTK in editable mode by running:

.. code-block:: text

    python -m pip install --editable .

Verify the installation by checking the version of the library:


.. code-block:: python

    from ansys.stk.core import __version__

    print(f"PySTK version is {__version__}")

.. jinja::

    .. code-block:: text

       >>> PySTK version is {{ PYSTK_VERSION }}

Install Tox
-----------

Once the project is installed, you can install `Tox`_. This is a cross-platform
automation tool. The main advantage of Tox is that it allows you to test your
project in different environments and configurations in a temporary and
isolated Python virtual environment. To install Tox, run:

.. code-block:: text

    python -m pip install tox

Alternatively, install Tox with `uv`_ and enable uv-backed environments:

.. code-block:: text

    uv tool install tox --with tox-uv

Check the installed version:

.. code-block:: text

    tox --version

To generate or refresh the project lock file for development, run:

.. code-block:: text

    uv lock

Finally, verify the installation by listing all the different environments
(automation rules) for PySTK:

.. code-block:: text

    python -m tox list

.. jinja:: toxenvs

    .. dropdown:: Default Tox environments
        :animate: fade-in
        :icon: three-bars

        .. list-table::
            :header-rows: 1
            :widths: auto

            * - Environment
              - Description
            {% for environment in envs %}
            {% set name, description  = environment.split("->") %}
            * - {{ name }}
              - {{ description }}
            {% endfor %}

.. _build-docker-containers:

Build the Docker containers
===========================

STK is containerized using Docker. This allows you to deploy the project in
multiple environments without having to worry about dependencies.

Although building a Docker container is not required if you have `STK software`_
installed on your local machine, it helps to isolate your entire development
environment.

To build the Docker containers, you need to have `Docker Engine`_ and `Docker
Compose`_ installed on your system.

Then, download the latest `STK Engine`_ artifacts for your platform.

Next, create a folder named ``distributions/`` inside the corresponding
``docker/<platform>/stk-engine/`` and place the artifacts inside this folder.

Ensure the ``ANSYSLMD_LICENSE_FILE=<PORT>@<HOSTNAME>`` environment variable is
set and that your license server has a valid license for running STK.

Build the docker images for your platform by running the corresponding Tox
environment:

.. jinja:: toxenvs

    .. dropdown:: Docker build environments
        :animate: fade-in
        :icon: three-bars

        .. list-table::
            :header-rows: 1
            :widths: auto

            * - Environment
              - Command
            {% for environment in envs %}
            {% set name, description  = environment.split("->") %}
            {% if name.startswith("docker-build")%}
            * - {{ name }}
              - python -m tox -e {{ name }}
            {% endif %}
            {% endfor %}

Building the Windows images requires accepting the license:

.. code-block:: text

    tox -e docker-build-windows_images -- agreeToLicense=yes

The build produces one base image, one image with a Python base, and one image
per supported Python version:

.. tab-set::

    .. tab-item:: Ubuntu

        .. code-block:: text

            ~$ docker images

            IMAGE                                       ID             DISK USAGE   CONTENT SIZE
            ansys/stk-13.2:dev-ubuntu22.04              0dabdfe303b3       8.06GB         3.04GB
            ansys/stk-13.2:dev-ubuntu22.04-pybase       c93dab83a65c       9.21GB         3.36GB
            ansys/stk-13.2:dev-ubuntu22.04-python3.11   b7d2e0eb90eb       8.94GB         3.24GB
            ansys/stk-13.2:dev-ubuntu22.04-python3.12   1b4bac1f7518       8.95GB         3.25GB
            ansys/stk-13.2:dev-ubuntu22.04-python3.13   54f55efae5a3       8.99GB         3.26GB
            ansys/stk-13.2:dev-ubuntu22.04-python3.14   7c1d8e7276c5       9.03GB         3.27GB

    .. tab-item:: Windows

        .. code-block:: text

            ~$ docker images

            IMAGE                                                                   ID             DISK USAGE   CONTENT SIZE   EXTRA
            ansys/stk-13.2:dev-windowsservercore-ltsc2019                           fba63d5cce9e       17.3GB             0B
            ansys/stk-13.2:dev-windowsservercore-ltsc2019-pybase                    5c66b083ba7f       17.3GB             0B
            ansys/stk-13.2:dev-windowsservercore-ltsc2019-python3.11                3ad836c75b7e       17.6GB             0B
            ansys/stk-13.2:dev-windowsservercore-ltsc2019-python3.12                588c444c0f30       17.6GB             0B
            ansys/stk-13.2:dev-windowsservercore-ltsc2019-python3.13                74fdf92ed167       17.6GB             0B
            ansys/stk-13.2:dev-windowsservercore-ltsc2019-python3.14                164e4c09f2c8       17.6GB             0B
            mcr.microsoft.com/dotnet/framework/runtime:4.8-windowsservercore-ltsc2019
                                                                                    8fbece662844       7.89GB             0B

Finally, run the container by running the corresponding Tox environment:

.. jinja:: toxenvs

    .. dropdown:: Docker run environments
        :animate: fade-in
        :icon: three-bars

        .. list-table::
            :header-rows: 1
            :widths: auto

            * - Environment
              - Command
            {% for environment in envs %}
            {% set name, description  = environment.split("->") %}
            {% if name.startswith("docker-run")%}
            * - {{ name }}
              - python -m tox -e {{ name }}
            {% endif %}
            {% endfor %}

Running the container creates a virtual environment inside it with all the
dependencies required to run the tests and build the documentation, including
Jupyter Lab. Pick the Python version in the environment name. For example:

- ``tox -f docker-run-windows_container-py311`` starts a Windows container
  with Python 3.11.
- ``tox -f docker-run-ubuntu_container-py312`` starts an Ubuntu container with
  Python 3.12.

.. _work-inside-containers:

Work inside the Docker containers
=================================

Once a container is running, Tox environments let you run commands, launch
Jupyter Lab, debug graphics, and clean up the container.

Execute a command
-----------------

Run any command inside the container with:

.. code-block:: text

    tox -f docker-exec-py3{11,12,13,14}-{ubuntu,windows}_container-{linux,windows}_host -- {command}

For example, to run ``ls -la`` inside an Ubuntu 22.04 container with
Python 3.14, run:

.. code-block:: text

    tox -f docker-exec-ubuntu_container-py314 -- ls -la

The following commands cover common tasks:

.. tab-set::

    .. tab-item:: Ubuntu

        Start an interactive shell:

        .. code-block:: text

            tox -f docker-exec-ubuntu_container-py314 -- /bin/bash

        Run the Aviator tests in no graphics mode:

        .. code-block:: text

            tox -f docker-exec-ubuntu_container-py314 -- pytest pystk/tests/generated/aviator_tests --target StkXNoGfx --exclude ExcludeOnLinux --exclude SEET --exclude PluginTests --exclude "Graphics Tests" --exclude "VO Tests" -vv

        Run the Aviator tests with graphics:

        .. code-block:: text

            tox -f docker-exec-ubuntu_container-py314 -- pytest pystk/tests/generated/aviator_tests --target StkX --exclude ExcludeOnLinux --exclude SEET --exclude PluginTests -vv

        Run the VGT tests in no graphics mode:

        .. code-block:: text

            tox -f docker-exec-ubuntu_container-py314 -- pytest pystk/tests/generated/vgt_tests --target StkXNoGfx --exclude ExcludeOnLinux --exclude SEET --exclude PluginTests --exclude "Graphics Tests" --exclude "VO Tests" -vv

        Run the VGT tests with graphics:

        .. code-block:: text

            tox -f docker-exec-ubuntu_container-py314 -- pytest pystk/tests/generated/vgt_tests --target StkX --exclude ExcludeOnLinux --exclude SEET --exclude PluginTests -vv

        Run the STK vehicle tests in no graphics mode, deselecting one test:

        .. code-block:: text

            tox -f docker-exec-ubuntu_container-py314 -- pytest pystk/tests/generated/stk_tests/vehicle --target StkXNoGfx --deselect=vehicle/satellite/astrogator/astrogator.py::EarlyBoundTests::test_CompBrowsCutCopyPaste --exclude ExcludeOnLinux --exclude SEET --exclude PluginTests --exclude "Graphics Tests" --exclude "VO Tests" -vv

        Run the STK tests with graphics:

        .. code-block:: text

            tox -f docker-exec-ubuntu_container-py314 -- pytest pystk/tests/generated/stk_tests --target StkX --exclude ExcludeOnLinux --exclude SEET --exclude PluginTests -vv

    .. tab-item:: Windows

        Start an interactive shell:

        .. code-block:: text

            tox -f docker-exec-windows_container-py314 -- cmd

        Run the Aviator tests in no graphics mode:

        .. code-block:: text

            tox -f docker-exec-windows_container-py314 -- pytest src/pystk/tests/generated/aviator_tests --target StkXNoGfx --exclude PluginTests --exclude "Graphics Tests" --exclude "VO Tests" -vv

        Run the Aviator tests with graphics:

        .. code-block:: text

            tox -f docker-exec-windows_container-py314 -- pytest src/pystk/tests/generated/aviator_tests --target StkX --exclude PluginTests -vv

        Run the VGT tests in no graphics mode:

        .. code-block:: text

            tox -f docker-exec-windows_container-py314 -- pytest src/pystk/tests/generated/vgt_tests --target StkXNoGfx --exclude PluginTests --exclude "Graphics Tests" --exclude "VO Tests" -vv

        Run the VGT tests with graphics:

        .. code-block:: text

            tox -f docker-exec-windows_container-py314 -- pytest src/pystk/tests/generated/vgt_tests --target StkX --exclude PluginTests -vv

        Run the STK vehicle tests in no graphics mode, deselecting one test:

        .. code-block:: text

            tox -f docker-exec-windows_container-py314 -- pytest src/pystk/tests/generated/stk_tests/vehicle --target StkXNoGfx --deselect=vehicle/satellite/astrogator/astrogator.py::EarlyBoundTests::test_CompBrowsCutCopyPaste --exclude PluginTests --exclude "Graphics Tests" --exclude "VO Tests" -vv

        Run the STK tests with graphics:

        .. code-block:: text

            tox -f docker-exec-windows_container-py314 -- pytest src/pystk/tests/generated/stk_tests --target StkX --exclude PluginTests -vv

Launch Jupyter Lab
------------------

Start `Jupyter Lab`_ inside the container with:

.. code-block:: text

    tox -f docker-lab-py3{11,12,13,14}-{ubuntu,windows}_container-{linux,windows}_host

Pick the Python version in the environment name. For example,
``tox -f docker-lab-py314-ubuntu_container-linux_host`` uses an Ubuntu
container with Python 3.14.

Once Jupyter Lab is running, open ``http://127.0.0.1:8888/lab?token=pystk`` in
your browser.

Debug in UI mode
----------------

STK renders its 2D and 3D graphics inside the container with ``xvfb``, which is
not visible by default. To debug issues such as failing graphics tests, start a
desktop inside the container:

.. code-block:: text

    tox -f docker-novnc-{ubuntu}_container-{py311,py312,py313}

Once the container is ready, open ``http://127.0.0.1:8888/vnc_auto.html`` in
your browser. This gives you a minimal X11 desktop based on `fluxbox`_, served
to the browser through VNC and `noVNC`_. The desktop opens an ``xterm`` with the
virtual environment for the Python tests already activated.

This mode also enables ``sudo`` for the ``stk`` user, whose password matches
the user name. Use it to install extra debugging tools such as ``gdb`` or
``valgrind``.

Stop and remove a container
---------------------------

Stop a running container with:

.. code-block:: text

    tox -f docker-stop-{ubuntu,windows}_container-{py311,py312,py313}

Remove a container with:

.. code-block:: text

    tox -f docker-rm-{ubuntu,windows}_container-{py311,py312,py313}


.. _run-tests:

Run the tests
=============

Once you have made your changes, you can run the tests to verify that your
modifications did not break the project. PySTK tests support different markers
to avoid running the whole suite of tests. These markers are associated with a
dedicated `Tox`_ environment.

.. jinja:: toxenvs

    .. dropdown:: Testing environments
        :animate: fade-in
        :icon: three-bars

        .. list-table::
            :header-rows: 1
            :widths: auto

            * - Environment
              - Command
            {% for environment in envs %}
            {% set name, description  = environment.split("->") %}
            {% if name.startswith("tests-")%}
            * - {{ name }}
              - python -m tox -e {{ name }}
            {% endif %}
            {% endfor %}


.. _regenerate-api-documentation-assets:

Regenerate API documentation assets
====================================

The API documentation extension reads generated assets from
``src/ansys/stk/extensions/api_doc/assets``. Regenerate an asset
after the public Python API changes. Each extractor below writes one of those
assets.

API reference
-------------

The API reference extractor reads the sources under ``src`` and writes
``src/ansys/stk/extensions/api_doc/assets/api_reference/api_reference.json``.
``ansys.stk.core.internal`` and ``ansys.stk.core.tools`` are excluded because
they are not part of the public API. Members whose name starts with an
underscore are skipped, so constructors (``__init__``) are not listed. The
extractor creates the output directory when that directory is missing.

Regenerate the API reference from the repository root:

.. code-block:: text

    python -m tox -e extract-api-reference

Confirm the checked-in file still matches the public sources:

.. code-block:: text

    python -m tox -e check-api-reference

The check regenerates the API reference and fails when the result differs from
``api_reference.json``. It does not modify the file.


.. _run-pipelines:

Run CI/CD pipelines
===================

PySTK has a set of CI/CD pipelines that are executed automatically when certain
events are detected in the repository. Some of these events include opening a
pull-request, labelling a pull-request, and tagging a commit.

.. important::

    The CI/CD pipelines are protected. Only team members of the ``PySTK
    developers team`` can run the pipelines. For non team members, a ``PySTK
    developers team`` member must authorize the CI/CD run for every new commit
    or change. This prevents unauthorized or malicious code from being executed
    in the runners.

You can label a pull-request to skip certain jobs in the pipeline. Supported
labels are listed in the `PySTK labels`_ page.

.. list-table::
    :widths: auto
    :header-rows: 1

    * - Label
      - Description
    * - ``style:skip``
      - Skip the style job
    * - ``docs:skip``
      - Skip the documentation job
    * - ``docs:examples``
      - Build the documentation with examples
    * - ``docs:api``
      - Build the documentation with API references
    * - ``tests:skip``
      - Skip the tests job
