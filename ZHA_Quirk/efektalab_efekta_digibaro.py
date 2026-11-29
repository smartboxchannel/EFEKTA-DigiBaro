"""ZHA quirk for EfektaLab EFEKTA_DigiBaro."""

from enum import Enum
from typing import Final

from zigpy.profiles import zha
from zigpy.quirks import CustomCluster

import zigpy.types as t
from enum import IntEnum
from zigpy.zcl.foundation import BaseAttributeDefs, ZCLAttributeDef
from zigpy.zcl.clusters.general import PowerConfiguration
from zigpy.zcl.clusters.measurement import PressureMeasurement, RelativeHumidity, TemperatureMeasurement
from zhaquirks.builder import QuirkBuilder

class BasicDataEnum(IntEnum):
    Barometer = 0
    TH = 1

class InvertEnum(IntEnum):
    BW = 0
    WB = 1

class EfektaDigibaroCluster0001Endpoint1(CustomCluster, PowerConfiguration):
    cluster_id = 0x0001

    class AttributeDefs(PowerConfiguration.AttributeDefs):
        basic_data = ZCLAttributeDef(id=0xF005, type=t.uint8_t, access='rw')
        invert_color = ZCLAttributeDef(id=0xF004, type=t.int16s, access='rw')

class EfektaDigibaroCluster0402Endpoint1(CustomCluster, TemperatureMeasurement):
    cluster_id = 0x0402

    class AttributeDefs(TemperatureMeasurement.AttributeDefs):
        temperature_offset = ZCLAttributeDef(id=0x0210, type=t.Single, access='rw')

class EfektaDigibaroCluster0403Endpoint1(CustomCluster, PressureMeasurement):
    cluster_id = 0x0403

    class AttributeDefs(PressureMeasurement.AttributeDefs):
        pressure_offset = ZCLAttributeDef(id=0x0210, type=t.Single, access='rw')

class EfektaDigibaroCluster0405Endpoint1(CustomCluster, RelativeHumidity):
    cluster_id = 0x0405

    class AttributeDefs(RelativeHumidity.AttributeDefs):
        humidity_offset = ZCLAttributeDef(id=0x0210, type=t.Single, access='rw')

(
    QuirkBuilder('EfektaLab', 'EFEKTA_DigiBaro')
    .friendly_name(model='EFEKTA_DigiBaro', manufacturer='EfektaLab')
    .replaces(EfektaDigibaroCluster0001Endpoint1, endpoint_id=1)
    .replaces(EfektaDigibaroCluster0402Endpoint1, endpoint_id=1)
    .replaces(EfektaDigibaroCluster0403Endpoint1, endpoint_id=1)
    .replaces(EfektaDigibaroCluster0405Endpoint1, endpoint_id=1)
    .prevent_default_entity_creation(endpoint_id=1, cluster_id=0x0001, unique_id_suffix='1-1')
    .prevent_default_entity_creation(endpoint_id=1, cluster_id=0x0402, unique_id_suffix='1-1026')
    .prevent_default_entity_creation(endpoint_id=1, cluster_id=0x0403, unique_id_suffix='1-1027')
    .prevent_default_entity_creation(endpoint_id=1, cluster_id=0x0405, unique_id_suffix='1-1029')
    .skip_configuration(True)
    .sensor(
        'measured_value',
            cluster_id=0x0402,
            endpoint_id=1,
            fallback_name='Temperature',
            unique_id_suffix='temperature',
            device_class='temperature',
            unit='°C',
            divisor=100,
            state_class='measurement',
    )
    .sensor(
        'measured_value',
            cluster_id=0x0405,
            endpoint_id=1,
            fallback_name='Humidity',
            unique_id_suffix='humidity',
            device_class='humidity',
            unit='%',
            divisor=100,
            state_class='measurement',
    )
    .sensor(
        'measured_value',
            cluster_id=0x0403,
            endpoint_id=1,
            fallback_name='Pressure',
            unique_id_suffix='pressure',
            device_class='pressure',
            unit='hPa',
            state_class='measurement',
    )
    .sensor(
        'battery_percentage_remaining',
            cluster_id=0x0001,
            endpoint_id=1,
            fallback_name='Battery',
            unique_id_suffix='battery',
            device_class='battery',
            unit='%',
            divisor=2,
            state_class='measurement',
    )
    .enum(
        'basic_data',
            BasicDataEnum,
            cluster_id=0x0001,
            endpoint_id=1,
            fallback_name='Basic_data',
            unique_id_suffix='basic_data',
            translation_key='basic_data',
    )
    .enum(
        'invert_color',
            InvertEnum,
            cluster_id=0x0001,
            endpoint_id=1,
            fallback_name='Invert_color',
            unique_id_suffix='invert_color',
            translation_key='invert_color',
    )
    .number(
        'pressure_offset',
            cluster_id=0x0403,
            endpoint_id=1,
            translation_key='pressure_offset',
            fallback_name='Pressure_offset',
            unique_id_suffix='pressure_offset',
            min_value=-50.0,
            max_value=50.0,
            step=1.0,
    )
    .number(
        'temperature_offset',
            cluster_id=0x0402,
            endpoint_id=1,
            translation_key='temperature_offset',
            fallback_name='Temperature_offset',
            unique_id_suffix='temperature_offset',
            min_value=-50.0,
            max_value=50.0,
            step=0.1,
    )
    .number(
        'humidity_offset',
            cluster_id=0x0405,
            endpoint_id=1,
            translation_key='humidity_offset',
            fallback_name='Humidity_offset',
            unique_id_suffix='humidity_offset',
            min_value=-50.0,
            max_value=50.0,
            step=0.1,
    )
    .add_to_registry()
)
