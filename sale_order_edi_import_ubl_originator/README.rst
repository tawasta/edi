.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=============================================
Extract OriginatorCustomerParty from sale UBL
=============================================

::

    Adds originator_partner_id field to sale order and picking.
    Partner to this field is extracted from UBL order.

    If Originator Partner is not found, it will be created.

Configuration
=============
::

    sale_order_import_ubl and sale_stock modules needs to be installed
    and appropriate EDI connections enabled to use the functionality
    in this module properly.

Usage
=====
::

    Import an order with EDI connection and check if Originator Partner
    has been set for the imported order.

Known issues / Roadmap
======================
::

    Check that there will not be a duplicate originator_partner_id
    field in use in some other module.

Credits
=======

Contributors
------------

* Timo Kekäläinen <timo.kekalainen@tawasta.fi>

Maintainer
----------

.. image:: http://tawasta.fi/templates/tawastrap/images/logo.png
   :alt: Oy Tawasta OS Technologies Ltd.
   :target: http://tawasta.fi/

This module is maintained by Oy Tawasta OS Technologies Ltd.
