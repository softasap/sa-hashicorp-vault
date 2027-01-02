********
Vagrant driver installation guide
********

Requirements
============

* Vagrant
* vagrant-libvirt provider (KVM/QEMU is the default provider)
* python-vagrant

Install
=======

.. code-block:: bash

    $ poetry install

Libvirt host prerequisites: active libvirt daemon, user in ``libvirt`` +
``kvm`` groups, ``/dev/kvm`` present.
