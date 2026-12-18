from datetime import timedelta
import logging
from homeassistant.core import HomeAssistant
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from custom_components.frisquet_connect_premium.core_setup_entity import async_initialize_entity
from custom_components.frisquet_connect_premium.entities.sensor.alarm import AlarmEntity
from custom_components.frisquet_connect_premium.entities.sensor.boiler_datetime import BoilerDateTime
from custom_components.frisquet_connect_premium.entities.sensor.core_consumption import (
    CoreConsumption,
)
from custom_components.frisquet_connect_premium.entities.sensor.core_thermometer import (
    CoreThermometer,
)
from custom_components.frisquet_connect_premium.entities.sensor.heating_consumption import (
    HeatingConsumptionEntity,
)
from custom_components.frisquet_connect_premium.entities.sensor.inside_thermometer import (
    InsideThermometerEntity,
)
from custom_components.frisquet_connect_premium.entities.sensor.last_update import LastUpdateEntity
from custom_components.frisquet_connect_premium.entities.sensor.outside_thermometer import (
    OutsideThermometerEntity,
)
from custom_components.frisquet_connect_premium.entities.sensor.sanitary_consumption import (
    SanitaryConsumptionEntity,
)
from custom_components.frisquet_connect_premium.entities.sensor.zone_exemption import (
    ZoneExemptionEntity,
)

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback):
    (initialization_success, coordinator) = await async_initialize_entity(hass, entry, __name__)
    if not initialization_success:
        async_add_entities([], update_before_add=True)
        return

    entities: list[CoreConsumption | CoreThermometer | AlarmEntity] = [
        SanitaryConsumptionEntity(coordinator),
        HeatingConsumptionEntity(coordinator),
        OutsideThermometerEntity(coordinator),
        AlarmEntity(coordinator),
        LastUpdateEntity(coordinator),
        BoilerDateTime(coordinator),
    ]
    for zone in coordinator.data.zones:
        entity = InsideThermometerEntity(coordinator, zone.label_id)
        entities.append(entity)
        exemption_entity = ZoneExemptionEntity(coordinator, zone.label_id)
        entities.append(exemption_entity)

    _LOGGER.debug(f"{len(entities)} entity/entities initialized")

    async_add_entities(entities, update_before_add=True)
