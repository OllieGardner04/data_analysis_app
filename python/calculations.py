import pandas as pd
import numpy  as np

from scipy.special import factorial, erf, gammaincc, betainc, comb

class distributions:
    def __init__(self, x):
        self.x = x
        self.n = len(self.x)

        self.methodDict = {"Normal":{"type": "continuous",
                                     "MOM":  self.normalMOM,
                                     "MLE":  self.normalMLE,
                                     "PDF":  self.normalPDF,
                                     "CDF":  self.normalCDF},
                           "Uniform":{"type": "continuous",
                                      "MOM":  self.uniformMOM,
                                      "MLE":  self.uniformMLE,
                                      "PDF":  self.uniformPDF,
                                      "CDF":  self.uniformCDF},
                           "Poisson":{"type": "discrete",
                                      "MOM":  self.poissonMOM,
                                      "MLE":  self.poissonMLE,
                                      "PDF":  self.poissonPDF,
                                      "CDF":  self.poissonCDF},
                           "Binomial":{"type": "discrete",
                                       "MOM":  self.binomialMOM,
                                       "MLE":  self.binomialMLE,
                                       "PDF":  self.binomialPDF,
                                       "CDF":  self.binomialCDF}}

    def normalMOM(self, mu = None, sigma = None):
        if mu == None and sigma == None:
            muMOM = np.mean(self.x)
            s2MOM  = 1/self.n * np.sum((self.x - np.mean(self.x))**2)
        elif mu == None and sigma != None:
            muMOM = np.mean(self.x)
            s2MOM  = sigma
        elif mu != None and sigma == None:
            muMOM = mu
            s2MOM  = 1/self.n * np.sum((self.x - mu)**2)
        else:
            muMOM = mu
            s2MOM = sigma**2

        sMOM = np.sqrt(s2MOM)

        return {"mu":    muMOM,
                "sigma": sMOM}  

    def normalMLE(self, mu = None, sigma = None):
        return self.normalMOM(mu, sigma)

    def uniformMOM(self, a = None, b = None):
        if a == None and b == None:
            aMOM = np.mean(self.x) - np.std(self.x)*np.sqrt(3)
            bMOM = np.mean(self.x) + np.std(self.x)*np.sqrt(3)
        elif a == None and b != None:
            aMOM = 2*np.mean(self.x) - b
            bMOM = b
        elif a != None and b == None:
            aMOM = a
            bMOM = 2*np.mean(self.x) - a
        else:
            aMOM = a
            bMOM = b

        return {"a": aMOM,
                "b": bMOM}

    def uniformMLE(self, a = None, b = None):
        if a == None and b == None:                
            aMLE = min(self.x)
            bMLE = max(self.x)
        elif a == None and b != None:
            aMLE = min(self.x)
            bMLE = b
        elif a != None and b == None:
            aMLE = a
            bMLE = max(self.x)
        else:
            aMLE = a
            bMLE = b

        return {"a": aMLE,
                "b": bMLE}

    def poissonMOM(self, lambdaVal = None):
        if lambdaVal == None:
            lambdaMOM = np.mean(self.x)
        else:
            lambdaMOM = lambdaVal

        return {"lambdaVal": lambdaMOM}

    def poissonMLE(self, lambdaVal = None):
        return self.poissonMOM(self, lambdaVal)

    def binomialMOM(self, n = None, p = None):
        if n == None and p == None:
            pMOM = 1 - (np.std(self.x)**2)/np.mean(self.x)
            nMOM = np.mean(self.x)/pMOM
        elif n == None and p != None:
            pMOM = p
            nMOM = np.mean(self.x)/p
        elif n != None and p == None:
            pMOM = np.mean(self.x)/n
            nMOM = n
        else:
            pMOM = p
            nMOM = n

        return {"n": nMOM,
                "p": pMOM}

    def binomialMLE(self, n = None, p = None):
        return

    def normalPDF(self, x, mu, sigma):
        return 1/(sigma * np.sqrt(2*np.pi)) * np.exp(-((x - mu)**2 / (2*sigma**2)))

    def normalCDF(self, x, mu, sigma):
        return 1/2 * (1 + erf((x - mu)/(sigma*np.sqrt(2))))

    def uniformPDF(self, x, a, b):
        return 1/(b-a)

    def uniformCDF(self, x, a, b):
        return (x-a)/(b-a)

    def poissonPDF(self, x, lambdaVal):        
        return (lambdaVal**x * np.exp(-lambdaVal))/factorial(x)

    def poissonCDF(self, x, lambdaVal):
        return gammaincc(np.floor(x+1), lambdaVal)

    def binomialPDF(self, x, n, p):
        return comb(n, x) * p**x * (1 - p)**(n - x)

    def binomialCDF(self, x, n, p):
        return betainc(n - np.floor(x), 1 + np.floor(x), 1 - p)

class kernels:
    def __init__(self, x, h):
        self.x = x
        self.n = len(x)
        self.h = h

        print(self.h)

    def uniform(self, u):
        return np.where(abs(u) <= 1, 1/2, 0)

    def triangular(self, u):
        return np.where(abs(u) <= 1, 1 - abs(u), 0)

    def epanechnikov(self, u):
        return np.where(abs(u) <= 1, 3/4 * (1 - u**2), 0)

    def biweight(self, u):
        return np.where(abs(u) <= 1, 15/16 * (1 - u**2)**2, 0)

    def triweight(self, u):
        return np.where(abs(u) <= 1, 35/32 * (1-u**2)**3, 0)

    def tricube(self, u):
        return np.where(abs(u) <= 1, 70/81 * (1 - abs(u)**3)**3, 0)

    def gaussian(self, u):
        return np.where(abs(u) <= 1, 1/np.sqrt(2*np.pi) * np.exp(-1/2 * u**2), 0)

    def cosine(self, u):
        return np.where(abs(u) <= 1, np.pi/4 * np.cos(np.pi/2 * u), 0)

    def logistic(self, u):
        return np.where(abs(u) <= 1, 1/(np.exp(u) + 2 + np.exp(-u)), 0)

    def sigmoid(self, u):
        return np.where(abs(u) <= 1, 2/np.pi * 1/(np.exp(u) + np.exp(-u)), 0)

    def silverman(self, u):
        return np.where(abs(u) <= 1, 1/2 * np.exp(-abs(u)/np.sqrt(2)) * np.sin(abs(u)/np.sqrt(2) + np.pi/4), 0)

    def KDE(self, x, kernel):
        self.x = np.array(self.x)
        
        return np.array([self.KDE_1(i, kernel) for i in x])

    def KDE_1(self, x, kernel):
        return 1/(self.n*self.h) * np.sum(kernel((x - self.x)/self.h))

