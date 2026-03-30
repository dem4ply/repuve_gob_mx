#!/usr/bin/env python
# -*- coding: utf-8 -*-
import time
import unittest
from repuve_gob_mx.site import url_repuve
from chibi_browser import Chibi_browser

from tests.test_basic import Test_repuve_gob_mx


@unittest.skip( 'no so necesarias' )
class Test_basic( Test_repuve_gob_mx ):
    def test_should_work( self ):
        self.assertTrue( self.browser )

    def test_browser_should_be_a_chibi_browser( self ):
        self.assertIsInstance( self.browser, Chibi_browser )

    def test_browser_current_url_should_be_expected( self ):
        url = self.browser.browser.current_url
        self.assertEqual( url, url_repuve )

    def test_inputs_should_return_4_fields( self ):
        inputs = self.browser.inputs
        self.assertIn( 'vin', inputs )
        self.assertIn( 'plate', inputs )
        self.assertIn( 'id', inputs )
        self.assertIn( 'registration_id', inputs )
        self.assertTrue( inputs.vin )
        self.assertTrue( inputs.plate )
        self.assertTrue( inputs.id )
        self.assertTrue( inputs.registration_id )

    def test_inputs_should_have_search( self ):
        self.browser.inputs
        buttons = self.browser.buttons
        self.assertIn( 'search', buttons )
        self.assertTrue( buttons.search )

    def test_navegation_test_inputs( self ):
        time.sleep( 1 )
        self.browser.plate = self.plate
        time.sleep( 5 )
        self.browser.plate.clear()

        time.sleep( 5 )
        self.browser.vin = self.vin
        time.sleep( 5 )
        self.browser.vin.clear()

        self.browser.id = '10000000'
        self.browser.id.clear()
        self.browser.registration_id = '10000000'
        self.browser.registration_id.clear()
        time.sleep( 5 )

        self.browser.registration_id = '10000000'
        self.browser.id = '10000000'
        self.browser.vin = self.vin
        self.browser.plate = self.plate
        time.sleep( 5 )
        self.browser.clear()
        time.sleep( 5 )
