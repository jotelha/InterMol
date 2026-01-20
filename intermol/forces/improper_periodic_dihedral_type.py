import parmed.unit as units

from intermol.decorators import accepts_compatible_units
from intermol.forces.abstract_dihedral_type import AbstractDihedralType


class ImproperPeriodicDihedralType(AbstractDihedralType):
    __slots__ = ['phi', 'k', 'multiplicity', 'improper']

    @accepts_compatible_units(None, None, None, None, 
                              phi=units.degrees,
                              k=units.kilojoules_per_mole,
                              multiplicity=units.dimensionless,
                              improper=None)
    def __init__(self, bondingtype1, bondingtype2, bondingtype3, bondingtype4, 
                 phi=0.0 * units.degrees,
                 k=0.0 * units.kilojoules_per_mole,
                 multiplicity=0.0 * units.dimensionless,
                 improper=True):
        AbstractDihedralType.__init__(self, bondingtype1, bondingtype2, bondingtype3, bondingtype4, improper)
        self.phi = phi
        self.k = k
        self.multiplicity = multiplicity


class ImproperPeriodicDihedral(ImproperPeriodicDihedralType):
    """
    stub documentation
    """
    def __init__(self, atom1, atom2, atom3, atom4, bondingtype1=None, bondingtype2=None, bondingtype3=None, bondingtype4=None, 
                 phi=0.0 * units.degrees,
                 k=0.0 * units.kilojoules_per_mole,
                 multiplicity=0.0 * units.dimensionless,
                 improper=True):
        self.atom1 = atom1
        self.atom2 = atom2
        self.atom3 = atom3
        self.atom4 = atom4
        ImproperPeriodicDihedralType.__init__(self, bondingtype1, bondingtype2, bondingtype3, bondingtype4, 
                phi=phi,
                k=k,
                multiplicity=multiplicity,
                improper=improper)