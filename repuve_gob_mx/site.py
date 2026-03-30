import random
import time
import logging
from selenium.common.exceptions import TimeoutException

from chibi.file.temp import Chibi_temp_path
from chibi.snippet.dict import replace_keys
from chibi_atlas import Chibi_atlas
from chibi_browser import Chibi_browser, wait_conditions
from repuve_gob_mx.exceptions import Max_retries_reach
from repuve_gob_mx.serializers import Repuve as Repuve_serializer


logger = logging.getLogger( 'repuve_gob_mx.browser' )


class Repuve_gob_mx( Chibi_browser ):
    def wait_inputs( self, tag='input', *, retry=1, max_retries=5 ):
        timeout = 10
        try:
            self.wait(
                timeout, f"esperando inputs del sitio por {timeout} segundos"
            ).until( wait_conditions.element.clickable.select( tag ), )
        except TimeoutException:
            logger.warning( f"repuve no regreso los {tag}" )
            if retry < max_retries:
                self.reset( wait=10 )
                return self.wait_inputs(
                    retry=retry + 1, max_retries=max_retries )
            else:
                logger.error(
                    f"alcanzo el numero maximo de reintentos: {max_retries} "
                    "para obtener los inputs"
                )
                raise

    def wait_success_alert( self, kind ):
        try:
            return self.wait(
                10,
                f"esperando a que termine de cargar la informacion de {kind}"
            ).until(
                wait_conditions.element.visible.select( 'div.alert-success' ) )
        except TimeoutException:
            logger.warning(
                f"repuve no regreso una alerta exitosa para {kind}" )
            import pdb
            pdb.set_trace()
            pass

    def _get_all_inputs( self ):
        self.wait_inputs()

        inputs = self.select( "input" )
        by_placeholder = {
            i.get_property( 'placeholder' ).lower(): i for i in inputs }
        try:
            result = Chibi_atlas( {
                'plate': by_placeholder[ 'ingresa tu placa' ],
                'vin': by_placeholder[ 'ingresa tu número de serie' ],
                'id': by_placeholder[ 'ingresa tu folio' ],
                'registration_id': by_placeholder[
                    'ingresa tu número de constancia de inscripción' ],
            } )
        except Exception:
            logger.error( "error cuadno buscaba los inputs" )
            for k in by_placeholder:
                logger.error( f"input encontrado: {k}" )
            raise
        return result

    def _get_all_buttons( self ):
        buttons = self.select( "button" )
        buttons = { b.text.lower().strip(): b for b in buttons }
        replace_keys(
            buttons,
            {
                'buscar': 'search',
                'exportar pdf': 'pdf_export',
            } )
        result = Chibi_atlas( buttons )
        return result

    @property
    def _info_section( self ):
        return self.select_one( "div.col-sm-12" )

    @property
    def current_tab( self ):
        current_tab = self._info_section.select_one( "ul li.active" )
        return current_tab.text.lower().strip()

    @property
    def tabs( self ):
        tabs = self._info_section.select( "ul li a" )
        tabs = { tab.text.lower().strip(): tab for tab in tabs }
        replace_keys(
            tabs,
            {
                'información del vehículo': 'vehicle_info',
                'robo usa/can': 'steal_usa_can',
                'avisos ministeriales/judiciales': 'legal_notices',
            } )
        return Chibi_atlas( tabs )

    @property
    def has_info_vehicle( self ):
        current_tab = self._info_section.select_one( "ul li.active" )
        return current_tab == 'información del vehículo'

    @property
    def info_vehicle( self ):
        result = Chibi_atlas()
        rows = self._info_section.select( 'table tr' )
        for row in rows:
            text = row.text.strip()
            key, value = text.split( ':', 1 )
            key = key.lower()
            result[ key ] = value.strip()
        return result

    @property
    def has_ok_button( self ):
        buttons = self.buttons
        for b in buttons:
            if b == 'ok' or b == 'o k':
                return True
        return False

    @property
    def is_recaptcha_fail( self ):
        return 'El reCaptcha no fue superado correctamente' in self.soup.text

    def sleep( self, wait=1, msg=None ):
        if msg is not None:
            logger.info( f"esperando {wait} segundos {msg}" )
        else:
            logger.info( f"esperando {wait} segundos" )
        time.sleep( wait )

    def fill_form( self, form ):
        for k, v in form.items():
            setattr( self, k, v )

    def click_on_search( self ):
        search = self.buttons.search
        search.click( random_coficient=3 )
        """
        actions = ActionChains( self.browser )
        actions.move_to_element( self.buttons.search ).perform()
        self.sleep( random.random() * 3 )
        actions.click( self.buttons.search ).perform()
        self.sleep( random.random() * 3 )
        """

    def reach_info_vehicle( self, form, *, retry=0, max_retries=5 ):
        self.fill_form( form )
        self.sleep( random.random() * 10 )
        self.click_on_search()
        self.sleep( 5 )
        self._retry_get_when_recaptcha_fail(
            form, retry=retry, max_retries=max_retries )

    def get( self, form, retry=0, max_retries=5, **kw ):
        self.reach_info_vehicle( form, )

        self.sleep( msg="esperar a que carge info" )
        info_vehicle = self.info_vehicle
        pre_result = Chibi_atlas( info_vehicle )
        try:
            self.tabs.fgj.click()
            pre_result.fgj = self.info_fgj

            self.tabs.ocra.click()
            pre_result.ocra = self.info_ocra

            self.tabs.steal_usa_can.click()
            pre_result.steal_usa_can = self.info_steal_usa_can

            self.tabs.legal_notices.click()
            pre_result.legal_notices = self.info_legal_notices

        except Exception as e:
            import pdb
            pdb.set_trace()
            pdb.post_mortem( e.__traceback__ )
            raise

        serializer = Repuve_serializer()
        parse = serializer.load( pre_result, many=False )
        result = Chibi_atlas( parse )

        return result

    @property
    def is_in_consult( self ):
        consult_url = 'ciudadania/consulta'
        return consult_url in self.browser.current_url

    def download_pdf( self, form, *, retry=1, max_retries=5  ):
        """
        regresa la lista de pdf descargados
        """
        if not self.is_in_consult:
            self.reach_info_vehicle( form )

        self.buttons.pdf_export.click()
        self.sleep( 1 )

        try:
            self.wait( timeout=120, msg="generando pdf" ).until(
                wait_conditions.element.invisible.select(
                    "div.ngx-spinner-overlay" )
            )
        except TimeoutException:
            logger.warning( "repuve no esta generando el pdf" )
            if retry < max_retries:
                self.reset( wait=10 )
                return self.download_pdf(
                    form,
                    retry=retry + 1, max_retries=max_retries )
            else:
                logger.error(
                    f"alcanzo el numero maximo de reintentos: {max_retries} "
                    "para descargar el pdf"
                )
                raise
        pdfs = self.download_folder + '*.pdf'
        for pdf in pdfs.ls():
            logger.info( f"pdf encontrado: {pdf}" )
        return list( pdfs.ls() )

    @property
    def info_fgj( self ):
        result = self.get_report( "fgj" )
        return result

    @property
    def info_ocra( self ):
        result = self.get_report( "ocra" )
        return result

    @property
    def info_steal_usa_can( self ):
        result = self.get_report( "steal_usa_can" )
        return result

    @property
    def info_legal_notices( self ):
        result = self.get_report( "legal_notices" )
        return result

    def get_report( self, kind ):
        result = Chibi_atlas()
        panel = self.wait_success_alert( kind )
        background = panel.value_of_css_property( 'background' ).lower()
        result.color = background
        if background.startswith( 'rgb(223, 240, 216)' ):
            result.message = panel.text.strip()
        else:
            logger.warning( "el reporte no es verde" )
            import pdb
            pdb.set_trace()
        return result

    @property
    def active_panel( self ):
        return self.select_one( "div.tab-pane.active div" )

    def _retry_get_when_recaptcha_fail( self, form, retry, max_retries ):
        if self.is_recaptcha_fail:
            if retry < max_retries:
                self.reset()
                self.sleep( 10, "no paso el capcha, volver a intentar" )
                return self.reach_info_vehicle(
                    form, retry=retry + 1, max_retries=max_retries )
            else:
                logger.error(
                    f"alcanzo el numero maximo de reintentos: {max_retries} "
                    "para obtener pasar el capcha"
                )
                raise Max_retries_reach(
                    "para pasar el capcha", max_retries=max_retries )

    @property
    def inputs( self ):
        return self._get_all_inputs()

    @property
    def buttons( self ):
        return self._get_all_buttons()

    def clear( self ):
        for i in self.inputs.values():
            i.clear()

    @property
    def plate( self ):
        return self.inputs.plate

    @plate.setter
    def plate( self, value ):
        self.inputs.plate.send_keys( value )

    @property
    def vin( self ):
        return self.inputs.vin

    @vin.setter
    def vin( self, value ):
        self.inputs.vin.send_keys( value )

    @property
    def id( self ):
        return self.inputs.id

    @id.setter
    def id( self, value ):
        self.inputs.id.send_keys( value )

    @property
    def registration_id( self ):
        return self.inputs.registration_id

    @registration_id.setter
    def registration_id( self, value ):
        self.inputs.registration_id.send_keys( value )


url_repuve = 'https://www2.repuve.gob.mx:8443/ciudadania/'
repuve_gob_mx = Repuve_gob_mx( url_repuve, download_folder=Chibi_temp_path() )
