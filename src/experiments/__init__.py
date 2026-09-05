
def __init__(

        self,

        output_directory

):

    self.output_directory = Path(output_directory)

    self.output_directory.mkdir(

        parents=True,

        exist_ok=True

    )

    self.execution_time = 0.0

    self.stage_times = {}

    self.status = "Not Started"

    self.current_stage = None

    self.error = None
    