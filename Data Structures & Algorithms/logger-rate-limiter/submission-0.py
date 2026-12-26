class Logger:

    def __init__(self):
        self.time_keeper = {} # {"message" : next allowed time -> t+10}

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        
        if message in self.time_keeper:
            if timestamp >= self.time_keeper[message]: # greater than t+10
                # first update the time_keeper dict
                self.time_keeper[message] = timestamp + 10
                return True
            else:
                return False

        # first time seeing this -> need to store and return True
        self.time_keeper[message] = timestamp + 10
        return True

# Your Logger object will be instantiated and called as such:
# obj = Logger()
# param_1 = obj.shouldPrintMessage(timestamp,message)
