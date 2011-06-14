    fn = '/home/danc/python/data/0611/0611SEF/e,rfhp1.0Hz,n,x,baha001-1SEF,f50lp'
    from pdf2py import pdf
    p = pdf.read(fn)
    p.data.setchannels('meg')
    p.data.getdata(0,p.data.pnts_in_file)
    pdf.write(p,p.data.data_block,'test')


