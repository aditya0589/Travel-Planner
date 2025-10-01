from langchain_core.messages import HumanMessage, AIMessage
from src.chains.itinary_chain import generate_itineary
from src.utils.logger import get_logger
from src.utils.custom_exception import CustomException

logger = get_logger(__name__)

class TravelPlanner:
    def __init__(self):
        self.messages=[]
        self.city = ""
        self.interests = []
        self.itirnary = []

        logger.info("Initialized travel planner instance")

    def set_city(self, city: str):
        try:
            self.city = city
            self.messages.append(HumanMessage(content=city))
            logger.info("city set successfully")
        except Exception as e:
            logger.error(f"Error while setting city: {e}")
            raise CustomException(f"Failed to set city: {e}")
    
    def set_interest(self, interest: str):
        try:
            self.interets = [i.strip() for i in interest.split(",")]
            self.messages.append(HumanMessage(content=interest))
            logger.info("Interest set succesfully")
        except Exception as e:
            logger.error(f"Error loading interest: {e}")
            raise CustomException(f"Failed to set interest: {e}")
        
    def create_itirnary(self):
        try:
            logger.info(f"creating inirnary for {self.city} and for interests: {self.interests}")
            itirnary = generate_itineary(self.city, self.interests)
            self.itirnary = itirnary
            self.messages.append(AIMessage(content=itirnary))
            logger.info("iternary generated succesfully")
            return self.itirnary
        except Exception as e:
            logger.error(f"Error while creating itirnary: {e}")
            raise CustomException(f"Failed to create itirnary: {e}")
