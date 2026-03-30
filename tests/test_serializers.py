import unittest
from chibi_atlas import Chibi_atlas
from repuve_gob_mx import repuve_gob_mx
from repuve_gob_mx.serializers import Repuve as Repuve_serializer


example_data_1 = {
    'año modelo': '2020',
    'clase': 'CAMIONETA',
    'datos complementarios': (
        'SUV AIRBAG BISONA+RIN 17+ FRENOS DE EST BUSAN, '
        'COREA DEL SUR 2.5L, L4 TRANSMISION CVT' ),
    'desplazamiento (cc/l)': '2.5L',
    'entidad que emplacó': 'MEXICO',
    'fecha de emplacado': '27/04/20',
    'fecha de inscripción': '29/11/19',
    'fecha de última actualización': '12/08/20',
    'fgj': {
        'color': (
            'rgb(223, 240, 216) none repeat scroll 0% 0% / auto '
            'padding-box border-box' ),
        'message': 'Sin Reporte de Robo'},
    'folio de constancia de inscripción': '13648545',
    'hora de inscripción': '12:57:30',
    'institución que lo inscribió': 'RENAULT MEXICO, S.A. DE C.V. (ARMADORA)',
    'legal_notices': {
        'color': (
            'rgb(223, 240, 216) none repeat scroll 0% 0% / '
            'auto padding-box border-box' ),
        'message': 'Sin Delito Diverso'},
    'marca': 'RENAULT',
    'modelo': 'KOLEOS',
    'número de cilindros': 'L4',
    'número de constancia de inscripción (nci)': '54JPD0OC',
    'número de ejes': '',
    'número de identificación vehicular (niv)': 'VF1HR2NB7LC334106',
    'número de puertas': '5 PUERTAS',
    'observaciones': 'NULL',
    'ocra': {
        'color': (
            'rgb(223, 240, 216) none repeat scroll 0% 0% / auto '
            'padding-box border-box' ),
        'message': 'Sin Reporte de ROBO'},
    'país de origen': 'FRANCIA',
    'placa': 'NXL4025',
    'planta de ensamble': 'BUSAN, COREA DEL SUR',
    'steal_usa_can': {
        'color': (
            'rgb(223, 240, 216) none repeat scroll 0% 0% / '
            'auto padding-box border-box' ),
        'message': 'Sin Reporte de Robo'},
    'tipo': 'SUV',
    'versión': 'TA INTENS 25 CVT'
}


class Test_serializers( unittest.TestCase ):
    def use_serializer( self, pre_result ):
        serializer = Repuve_serializer()
        parse = serializer.load( pre_result, many=False )
        result = Chibi_atlas( parse )
        return result

    def test_serializer_should_work( self ):
        result = self.use_serializer( example_data_1 )
        self.assertTrue( result )
