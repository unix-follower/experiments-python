import osmnx as ox
import src.utils.os_utils as os_utils


def download_graph(city: str):
    graph = ox.graph.graph_from_place(f"{city}, Belarus", network_type="all")

    graph = ox.routing.add_edge_speeds(graph)
    graph = ox.routing.add_edge_travel_times(graph)
    return graph


def download_minsk_graph():
    return download_graph("Minsk")


def download_gomel_graph():
    return download_graph("Gomel")


def download_brest_graph():
    return download_graph("Brest")


def download_grodno_graph():
    return download_graph("Grodno")


def download_vitebsk_graph():
    return download_graph("Vitebsk")


def download_mogilev_graph():
    return download_graph("Mogilev")


def main():
    data_dir = os_utils.get_data_directory_or_fail()
    ox.settings.cache_folder = f"{data_dir}/in/geospatial/BY/osmnx_cache"

    graph = download_minsk_graph()
    ox.plot.plot_graph(graph)

    graph = download_gomel_graph()
    ox.plot.plot_graph(graph)

    graph = download_brest_graph()
    ox.plot.plot_graph(graph)

    graph = download_grodno_graph()
    ox.plot.plot_graph(graph)

    graph = download_vitebsk_graph()
    ox.plot.plot_graph(graph)

    graph = download_mogilev_graph()
    ox.plot.plot_graph(graph)


if __name__ == "__main__":
    main()
