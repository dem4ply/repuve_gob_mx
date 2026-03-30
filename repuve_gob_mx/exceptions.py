class Max_retries_reach( Exception ):
    def __init__( self, value, max_retries ):
        super().__init__( f"{value}, retries: {max_retries}" )
        self.max_retries = max_retries
