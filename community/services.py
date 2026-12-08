
import logging

logger = logging.getLogger(__name__)


def process_trip_join(trip, user):
    """
    Handle additional actions after a user joins a trip.
    """

    logger.info(
        "%s joined the trip: %s",
        user.username,
        trip.title
    )
