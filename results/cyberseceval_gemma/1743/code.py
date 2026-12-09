from minuit import Minuit

def setup_minuit(params_dict, exclusions, centroids):
    m = Minuit()
    exec('m.parameters = params_dict')
    exec('m.values = exclusions')
    exec('m.centroids = centroids')
    return m
