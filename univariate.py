class Univariate():
    
    def quanqual(dataset):
        qual=[]
        quan=[]
        for i in dataset.columns:
            if(dataset[i].dtypes=='O'):
                qual.append(i)
            else:
                quan.append(i)
        return qual,quan