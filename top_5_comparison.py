
def top_similar_5_comaprison_raw_VS_std_for_each_metric(engine,metrics):

    #Comparison bet raw and standrized similar top 5
    #Euclidean
    euclidean_raw = engine.get_shorlist(metrics.euclidan_metirc,engine.raw_features_named)
    euclidean_std = engine.get_shorlist(metrics.euclidan_metirc,engine.standarized_features_named)
    top5_euclidean_raw = engine.get_top_5(euclidean_raw)
    top5_euclidean_std = engine.get_top_5(euclidean_std)
    print("Euclidean - Raw:\n", top5_euclidean_raw)
    print("\nEuclidean - Standardized:\n", top5_euclidean_std)
    #Manhattan
    manhattan_raw = engine.get_shorlist(metrics.Manhattan_distance,engine.raw_features_named)
    manhattan_std = engine.get_shorlist(metrics.Manhattan_distance,engine.standarized_features_named)
    top5_manhattan_raw = engine.get_top_5(manhattan_raw)
    top5_manhattan_std = engine.get_top_5(manhattan_std)
    print("Manhattan- Raw:\n", top5_manhattan_raw)
    print("\nManhattan - Standardized:\n", top5_manhattan_std)
    #Cosine Similarity
    Cosine_raw = engine.get_shorlist(metrics.Cosine_Similarity,engine.raw_features_named)
    Cosine_std = engine.get_shorlist(metrics.Cosine_Similarity,engine.standarized_features_named)
    top5_Cosine_raw = engine.get_top_5(Cosine_raw, ascending=False)
    top5_Cosine_std = engine.get_top_5(Cosine_std, ascending=False)
    print("Cosine Similarity - Raw:\n", top5_Cosine_raw)
    print("\nCosine Similarity - Standardized:\n", top5_Cosine_std)
    #Pearson correlation
    Pearson_raw = engine.get_shorlist(metrics.pearson_correlation,engine.raw_features_named)
    Pearson_std = engine.get_shorlist(metrics.pearson_correlation,engine.standarized_features_named)
    top5_Pearson_raw = engine.get_top_5(Pearson_raw, ascending=False)
    top5_Pearson_std = engine.get_top_5(Pearson_std, ascending=False)

    print("Pearson Correlation - Raw:\n", top5_Pearson_raw)
    print("\nPearson Correlation:\n", top5_Pearson_std)


    #we return this list latter will be used in the metrics_comaprsion_file
    #need for the top5_result for each metric to compare each metric
    return {
        'Euclidean' : top5_euclidean_std,
        'Manhattan' : top5_manhattan_std,
        'Cosine' : top5_Cosine_std,
        'Pearson' : top5_Pearson_std
    }