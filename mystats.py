class StatisticsTool:
    def __init__(self, data):
        self.data = data
        
    # mean() 
    def calculate_mean(self):
        result = sum(self.data) / len(self.data)
        return result