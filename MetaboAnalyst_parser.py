import pandas as pd

def MetaboParser(path: str, name: str, format = '.xlsx') :
    '''
    Parse MetaboAnalystR output to a classic dataframe with
    samples in rows and features in columns.

    :param path: Path to the MetaboAnalyst output in .csv format.
    :type path: str
    :param name: Name of the parsed dataset.
    :type name: str
    :param: format: Format for the parsed dataset. Options are '.xlsx' or '.csv'. Default is '.xlsx'.
    :type format: str

    :return : Parsed DataFrame as .xlsx file
    '''
    
    df = pd.read_csv(path, low_memory=False)
    labels = df.iloc[0,:]
    df = df.iloc[1:,:].T
    df.columns = df.iloc[0,:]
    df.drop('Sample', axis = 0, inplace=True)
    s = df.select_dtypes(include='object').columns
    df[s] = df[s].astype("float")
    df['Group'] = labels

    if format == '.xlsx':
        return df.to_excel(f'{name}.xlsx')
    elif format ==  '.csv':
        return df.to_csv(f'{name}.csv')


