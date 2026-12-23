from search import scan,np
n=np.load('170817.npz')
scan(n['event'],'wide',low=60,high=1000,psd=n['psd'],event='170817',half=.12)
