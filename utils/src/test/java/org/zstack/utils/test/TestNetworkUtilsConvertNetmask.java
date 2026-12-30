package org.zstack.utils.test;

import org.junit.Test;
import org.zstack.utils.network.NetworkUtils;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertThrows;

public class TestNetworkUtilsConvertNetmask {
    @Test
    public void testBoundaryAndRepresentativePrefixes() {
        assertEquals("0.0.0.0", NetworkUtils.convertNetmask(0));
        assertEquals("128.0.0.0", NetworkUtils.convertNetmask(1));
        assertEquals("255.0.0.0", NetworkUtils.convertNetmask(8));
        assertEquals("255.255.0.0", NetworkUtils.convertNetmask(16));
        assertEquals("255.255.255.0", NetworkUtils.convertNetmask(24));
        assertEquals("255.255.255.254", NetworkUtils.convertNetmask(31));
        assertEquals("255.255.255.255", NetworkUtils.convertNetmask(32));
    }

    @Test
    public void testRejectsNullAndOutOfRangePrefixes() {
        Integer[] invalidPrefixes = {null, -1, -32, 33, 64, Integer.MIN_VALUE, Integer.MAX_VALUE};

        for (Integer prefix : invalidPrefixes) {
            IllegalArgumentException exception = assertThrows(IllegalArgumentException.class,
                    () -> NetworkUtils.convertNetmask(prefix));
            assertEquals("IPv4 prefix length must be between 0 and 32", exception.getMessage());
        }
    }
}
