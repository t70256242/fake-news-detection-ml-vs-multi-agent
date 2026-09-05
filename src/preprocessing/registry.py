from .config import PIPELINE_REGISTRY


class PipelineRegistry:

    @staticmethod
    def get(name):

        return PIPELINE_REGISTRY[name]

    @staticmethod
    def list():

        return list(PIPELINE_REGISTRY.values())

    @staticmethod
    def names():

        return list(PIPELINE_REGISTRY.keys())
    