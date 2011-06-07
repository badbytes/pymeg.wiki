Howto read in all three files (config, headshape, header)

The quickest way is to use the pdf module. Give the data file as any argument and this module, reads the data file header and associated config and headshape files from the same dir.


	from pdf2py import pdf
	p=pdf.read('/home/danc/python/data/e,rfhp1.0Hz,COH')

This will return 3 elements (p.cfg, p.hdr, p.hs) which have within each the configuration information, header info, and the headshape

As an example, if we wanted to know how many epoch were in the file…


	p.hdr.header_data.input_epochs

And you get for example a return of 5, which equals the number of epochs in the coil on head datafile.

array([5], dtype=uint32)

	p.cfg.data_total_chans

Will return the number of channels from the configuration file.

	p.hs.hs_point

Will return all of the headshape points in the headshape file.
